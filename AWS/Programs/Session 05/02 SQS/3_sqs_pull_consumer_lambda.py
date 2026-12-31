
"""
3_sqs_pull_consumer_lambda.py

AWS SQS Pull-Based Consumer using AWS Lambda and Boto3.

Workflow:
1. Pull messages from SQS using receive_message()
2. Process each message using business logic
3. Delete successfully processed messages
4. Leave failed messages for retry
5. Return processing summary
"""

import os
import json
import logging

import boto3

from typing import Any


# ============================================================
# LOGGING CONFIGURATION
# ============================================================

logging.basicConfig(level=logging.INFO)

LOGGER = logging.getLogger(__name__)


# ============================================================
# SQS CLIENT AND QUEUE URL
# ============================================================

sqs_client = boto3.client("sqs")

QUEUE_URL = os.environ["SQS_QUEUE_URL"]


# ============================================================
# FUNCTION 1: RECEIVE MESSAGES FROM SQS
# ============================================================

def receive_messages(
    max_messages: int = 5,
    wait_time: int = 5
) -> list[dict]:
    """
    Pull messages from the SQS queue using long polling.

    Parameters:
        max_messages: Number of messages to fetch (1-10).
        wait_time: Long polling wait time in seconds (0-20).

        0  = Short polling
        >0 = Long polling

    Returns:
        List of received SQS messages.
    """

    if not 1 <= max_messages <= 10:
        raise ValueError("max_messages must be between 1 and 10")

    if not 0 <= wait_time <= 20:
        raise ValueError("wait_time must be between 0 and 20")

    response = sqs_client.receive_message(
        QueueUrl=QUEUE_URL,

        # Maximum number of messages in one call
        MaxNumberOfMessages=max_messages,

        # Long polling wait time
        WaitTimeSeconds=wait_time,

        # Request all available system attributes
        AttributeNames=["All"],

        # Fetch custom message attributes
        MessageAttributeNames=["All"]
    )

    # If queue is empty, Messages key may not exist
    messages = response.get("Messages", [])

    LOGGER.info(
        "Received %d messages from SQS",
        len(messages)
    )

    return messages


# ============================================================
# FUNCTION 2: DELETE MESSAGE FROM SQS
# ============================================================

def delete_message(receipt_handle: str) -> None:
    """
    Delete a message from the queue after successful processing.

    ReceiptHandle is a temporary token that identifies
    a particular receive of the message.
    """

    sqs_client.delete_message(
        QueueUrl=QUEUE_URL,
        ReceiptHandle=receipt_handle
    )

    LOGGER.info(
        "Message deleted from queue (ReceiptHandle: %s...)",
        receipt_handle[:20]
    )


# ============================================================
# FUNCTION 3: BUSINESS LOGIC - PROCESS ORDER
# ============================================================

def process_order(order: dict[str, Any]) -> None:
    """
    Process a single order record.

    Same business logic as the event-driven Lambda example.
    """

    LOGGER.info("=" * 60)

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

    # Process individual order items
    for item in order.get("items", []):

        LOGGER.info(
            "  - %s x%d @ $%.2f = $%.2f",
            item["product_name"],
            item["quantity"],
            item["unit_price"],
            item["line_total"]
        )

    LOGGER.info(
        "Order %s processed successfully ✓",
        order["order_id"]
    )


# ============================================================
# LAMBDA HANDLER - MAIN ENTRY POINT
# ============================================================

def lambda_handler(
    event: dict[str, Any],
    context: Any
) -> dict[str, Any]:
    """
    Entry point - invoked manually via console Test button,
    CLI, or API.

    Workflow:
        1. Pull messages from SQS
        2. Process each message
        3. Delete processed messages

    Optional test event parameters:

    {
        "max_messages": 10,
        "wait_time": 5
    }
    """

    LOGGER.info("=" * 60)
    LOGGER.info("SQS Pull Consumer Lambda invoked (manual trigger)")
    LOGGER.info("=" * 60)

    # Allow overriding defaults via test event payload
    max_messages = event.get("max_messages", 5)
    wait_time = event.get("wait_time", 5)

    LOGGER.info(
        "Polling SQS - max_messages=%d, wait_time=%ds",
        max_messages,
        wait_time
    )

    # --------------------------------------------------------
    # STEP 1: RECEIVE MESSAGES FROM SQS
    # --------------------------------------------------------

    messages = receive_messages(
        max_messages=max_messages,
        wait_time=wait_time
    )

    if not messages:

        LOGGER.info(
            "No messages available in the queue. Exiting."
        )

        return {
            "statusCode": 200,
            "body": {
                "message": "No messages in queue.",
                "processed": 0
            }
        }

    # --------------------------------------------------------
    # STEP 2 & 3: PROCESS AND DELETE ON SUCCESS
    # --------------------------------------------------------

    processed_count = 0
    failed_count = 0

    for message in messages:

        message_id = message["MessageId"]

        receipt_handle = message["ReceiptHandle"]

        try:

            # ------------------------------------------------
            # LOG SQS SYSTEM ATTRIBUTES
            # ------------------------------------------------

            sys_attrs = message.get("Attributes", {})

            LOGGER.info(
                "Message ID: %s | Receive Count: %s | Sent At: %s",
                message_id,
                sys_attrs.get(
                    "ApproximateReceiveCount", "N/A"
                ),
                sys_attrs.get(
                    "SentTimestamp", "N/A"
                )
            )

            # ------------------------------------------------
            # LOG CUSTOM MESSAGE ATTRIBUTES
            # ------------------------------------------------

            msg_attrs = message.get("MessageAttributes", {})

            if msg_attrs:

                LOGGER.info(
                    "Message Attributes -> order_status=%s, customer_city=%s",

                    msg_attrs.get(
                        "order_status", {}
                    ).get("StringValue", "N/A"),

                    msg_attrs.get(
                        "customer_city", {}
                    ).get("StringValue", "N/A")
                )

            # ------------------------------------------------
            # PARSE MESSAGE BODY (JSON STRING -> DICT)
            # ------------------------------------------------

            order = json.loads(message["Body"])

            # ------------------------------------------------
            # PROCESS THE ORDER
            # ------------------------------------------------

            process_order(order)

            # ------------------------------------------------
            # DELETE MESSAGE ONLY AFTER SUCCESSFUL PROCESSING
            # ------------------------------------------------

            # If processing fails before this line,
            # the message stays in the queue.
            # It can be retried after VisibilityTimeout.

            delete_message(receipt_handle)

            processed_count += 1

        except Exception as exc:

            LOGGER.exception(
                "Failed to process message %s: %s",
                message_id,
                exc
            )

            # DO NOT DELETE.
            # Message will become visible again after
            # VisibilityTimeout and can be retried or
            # eventually sent to DLQ if configured.

            failed_count += 1

    # --------------------------------------------------------
    # FINAL PROCESSING SUMMARY
    # --------------------------------------------------------

    summary = {
        "statusCode": 200,

        "body": {
            "message": "Pull-based processing complete.",

            "total_received": len(messages),

            "processed": processed_count,

            "failed": failed_count,
        },
    }

    LOGGER.info("=" * 60)

    LOGGER.info(
        "Summary: %s",
        json.dumps(summary)
    )

    LOGGER.info("=" * 60)

    return summary
