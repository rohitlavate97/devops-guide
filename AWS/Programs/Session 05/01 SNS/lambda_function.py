
"""
Lambda example: Listen to S3 creation events and send
Success or Failed notifications through Amazon SNS.

Expected flow:
1. S3 uploads trigger this Lambda.
2. Lambda extracts bucket, object key, event name and event time.
3. On success, it publishes a Success notification to SNS.
4. On failure, it publishes a Failed notification to SNS.



for testing:


{
  "Records": [
    {
      "eventVersion": "2.1",
      "eventSource": "aws:s3",
      "awsRegion": "us-east-1",
      "eventTime": "2026-03-14T10:15:30.000Z",
      "eventName": "ObjectCreated:Put",
      "s3": {
        "bucket": {
          "name": "my-demo-source-bucket"
        },
        "object": {
          "key": "incoming/orders.csv",
          "size": 1024
        }
      }
    }
  ]
}


"""

import json
import logging
import os
from typing import Any
from urllib.parse import unquote_plus

import boto3


# Configure logging
LOGGER = logging.getLogger()
LOGGER.setLevel(logging.INFO)


# Reuse clients across invocations to avoid recreating them
# for every request.
sns_client = boto3.client("sns")

TOPIC_ARN = os.environ["SNS_TOPIC_ARN"]


def publish_status(subject: str, message: dict[str, Any]) -> None:
    """Publish a JSON message to the configured SNS topic."""

    sns_client.publish(
        TopicArn=TOPIC_ARN,
        Subject=subject,
        Message=json.dumps(message, indent=2),
    )


def parse_s3_event(event: dict[str, Any]) -> dict[str, Any]:
    """Extract the main fields we care about from the first S3 event record."""

    records = event.get("Records", [])

    if not records:
        raise ValueError("No S3 records found in the event")

    record = records[0]

    bucket_name = record["s3"]["bucket"]["name"]
    object_key = unquote_plus(record["s3"]["object"]["key"])

    return {
        "bucket_name": bucket_name,
        "object_key": object_key,
        "event_name": record["eventName"],
        "event_time": record["eventTime"],
        "aws_region": record["awsRegion"],
    }


def lambda_handler(
    event: dict[str, Any],
    context: Any
) -> dict[str, Any]:
    """Handle the S3 event and publish the result to SNS."""

    LOGGER.info("Received event: %s", json.dumps(event))

    try:
        parsed_event = parse_s3_event(event)

        success_message = {
            "status": "SUCCESS",
            "message": "S3 event processed successfully.",
            "details": parsed_event,
        }

        publish_status(
            subject="Success",
            message=success_message
        )

        LOGGER.info("Success notification sent to SNS")

        return {
            "statusCode": 200,
            "body": success_message,
        }

    except Exception as exc:

        failure_message = {
            "status": "FAILED",
            "message": "S3 event processing failed.",
            "error": str(exc),
            "raw_event": event,
        }

        publish_status(
            subject="Failed",
            message=failure_message
        )

        LOGGER.exception("Failure notification sent to SNS")

        return {
            "statusCode": 500,
            "body": failure_message,
        }
