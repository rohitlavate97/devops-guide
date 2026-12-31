
"""
Lambda 2 - SQS Event-Driven Consumer

Trigger:
    SQS (via Event Source Mapping configured in Lambda)

Purpose:
    Automatically invoked when messages arrive in the SQS queue.
    Processes each order record, performs business logic, and logs
    the results.

Architecture:
    SQS Queue ---> Event Source Mapping ---> This Lambda

How SQS triggers Lambda:
    1. AWS polls the SQS queue on your behalf.
    2. Messages are delivered in batches.
    3. If Lambda succeeds, AWS deletes successfully processed messages.
    4. If Lambda fails, messages become visible again after the
       Visibility Timeout.
    5. After maxReceiveCount retries, messages move to the DLQ
       if one is configured.

Environment variables:
    None - this Lambda reads from the event payload.

IAM permissions required:
    sqs:ReceiveMessage
    sqs:DeleteMessage
    sqs:GetQueueAttributes

    These permissions are normally granted through the Lambda
    execution role for the SQS event source mapping.
"""

import json
import logging
from typing import Any


# ============================================================
# Logger setup
# ============================================================

LOGGER = logging.getLogger()
LOGGER.setLevel(logging.INFO)


# ============================================================
# Business logic - Process individual order
# ============================================================

def process_order(order: dict[str, Any]) -> dict[str, Any]:
    """
    Simulate business logic on a single order.

    In a real-world scenario this could:
        - Write to DynamoDB / RDS
        - Call a payment gateway
        - Trigger a Step Functions workflow
        - Send a confirmation email via SES

    For this demo, we simply enrich the order with a processing flag.
    """

    LOGGER.info("-" * 60)

    LOGGER.info(
        "Processing Order ID : %s",
        order["order_id"]
    )

    LOGGER.info(
        "Customer            : %s (%s)",
        order["customer_name"],
        order["customer_city"]
    )

    LOGGER.info(
        "Order Status        : %s",
        order["order_status"]
    )

    LOGGER.info(
        "Total Amount        : $%.2f",
        order["total_amount"]
    )

    # Log each line item
    for item in order.get("items", []):
        LOGGER.info(
            "  * %s x%d @ $%.2f = $%.2f",
            item["product_name"],
            item["quantity"],
            item["unit_price"],
            item["line_total"]
        )

    # Simulate processing result
    processed_order = {
        **order,
        "processing_status": "PROCESSED",
        "processed_by": "sqs-event-consumer-lambda",
    }

    LOGGER.info(
        "Order %s processed successfully",
        order["order_id"]
    )

    return processed_order


# ============================================================
# Lambda Handler - SQS Event Consumer
# ============================================================

def lambda_handler(
    event: dict[str, Any],
    context: Any
) -> dict[str, Any]:
    """
    Entry point - invoked automatically by the SQS Event Source Mapping.

    Key points about the event payload:

    - event["Records"] contains a LIST of SQS messages (batch).
    - Each record contains:
        record["body"]               -> Actual JSON message
        record["messageId"]          -> SQS-assigned message ID
        record["receiptHandle"]      -> Used internally by AWS
        record["messageAttributes"]  -> Custom producer metadata
        record["attributes"]         -> SQS system attributes

    IMPORTANT:
        If you raise an exception, the entire batch can be retried.

        For partial batch failure handling, enable
        "ReportBatchItemFailures" in the Event Source Mapping
        configuration and return the batchItemFailures response.
    """

    LOGGER.info("=" * 60)
    LOGGER.info("SQS Event Consumer Lambda invoked")
    LOGGER.info(
        "Number of records in this batch: %d",
        len(event.get("Records", []))
    )
    LOGGER.info("=" * 60)

    # Track failures for partial batch failure reporting
    batch_item_failures = []
    successful_count = 0

    # Process each SQS message
    for record in event.get("Records", []):

        message_id = record["messageId"]

        try:

            # --------------------------------------------
            # Parse the SQS message body
            # --------------------------------------------

            # The body is a JSON string serialized by producer.
            order = json.loads(record["body"])

            # --------------------------------------------
            # Log useful SQS metadata
            # --------------------------------------------

            attributes = record.get("attributes", {})

            LOGGER.info(
                "Message ID: %s | Receive Count: %s | Sent At: %s",
                message_id,
                attributes.get("ApproximateReceiveCount", "N/A"),
                attributes.get("SentTimestamp", "N/A")
            )

            # Log custom message attributes
            message_attributes = record.get(
                "messageAttributes", {}
            )

            if message_attributes:
                LOGGER.info(
                    "Message Attributes: %s",
                    message_attributes
                )

            # --------------------------------------------
            # Process the order
            # --------------------------------------------

            processed_order = process_order(order)

            LOGGER.info(
                "Processed Order Result: %s",
                json.dumps(processed_order)
            )

            successful_count += 1

        except Exception as exc:

            LOGGER.exception(
                "Failed to process message %s: %s",
                message_id,
                exc
            )

            # Report this message as failed so only THIS message
            # is retried, not the entire batch.
            batch_item_failures.append({
                "itemIdentifier": message_id
            })

    # ========================================================
    # Batch processing summary
    # ========================================================

    LOGGER.info("=" * 60)

    LOGGER.info(
        "Batch complete - %d succeeded, %d failed",
        successful_count,
        len(batch_item_failures)
    )

    LOGGER.info("=" * 60)

    # ========================================================
    # Partial Batch Failure Response
    # ========================================================

    # To use this, you MUST enable "ReportBatchItemFailures"
    # in your Event Source Mapping configuration.
    #
    # If batch_item_failures is empty:
    #     All messages are considered successful.
    #
    # If batch_item_failures has entries:
    #     Only those messages are retried.
    #
    # AWS ignores this response for partial failure handling
    # unless ReportBatchItemFailures is enabled.

    return {
        "batchItemFailures": batch_item_failures
    }
