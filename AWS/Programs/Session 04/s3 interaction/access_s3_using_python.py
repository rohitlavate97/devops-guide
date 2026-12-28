
"""
S3 Access Using Python (boto3)

This script demonstrates how to interact with AWS S3 using the boto3 library.
It covers common S3 operations such as listing buckets, uploading, downloading,
reading, and deleting objects.

Documentation:
    - boto3 S3 Client: https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/s3.html#client
                       https://docs.aws.amazon.com/boto3/latest/reference/services/s3.html
    - AWS S3 Documentation: https://docs.aws.amazon.com/s3/index.html

Prerequisites:
    pip install boto3

    Configure AWS credentials using one of the following methods:
    1. AWS CLI: run aws configure
    2. Environment variables
    3. IAM role (when running on EC2 or Lambda)
"""

import boto3
import json
from botocore.exceptions import ClientError


def get_s3_client():
    """Create and return an S3 client using default credentials."""
    return boto3.client("s3")



def list_buckets():
    """List all S3 buckets in the AWS account."""

    s3 = get_s3_client()
    response = s3.list_buckets()

    print("S3 Buckets:")

    # Print complete AWS response in formatted JSON
    print(json.dumps(response, indent=4, default=str))

    # Print bucket names and creation dates
    for bucket in response["Buckets"]:
        print(
            f" - {bucket['Name']} "
            f"(created: {bucket['CreationDate']})"
        )


def list_objects(bucket_name, prefix=""):
    """
    List all objects in a given S3 bucket.

    Args:
        bucket_name: Name of the S3 bucket.
        prefix: Filter objects whose keys start with this prefix.
    """
    s3 = get_s3_client()

    print(
        f"\nObjects in '{bucket_name}' "
        f"(prefix='{prefix}'):"
    )

    response = s3.list_objects_v2(
        Bucket=bucket_name,
        Prefix=prefix
    )

    if "Contents" not in response:
        print("  (no objects found)")
        return

    for obj in response["Contents"]:
        print(
            f" - {obj['Key']} "
            f"(Size: {obj['Size']} bytes)"
        )


def upload_file(bucket_name, file_path, object_key):
    """
    Upload a local file to an S3 bucket.

    Args:
        bucket_name: Target S3 bucket name.
        file_path: Path to the local file.
        object_key: S3 key where the file will be stored.
    """
    s3 = get_s3_client()

    s3.upload_file(
        file_path,
        bucket_name,
        object_key
    )

    print(
        f"Uploaded '{file_path}' to "
        f"s3://{bucket_name}/{object_key}"
    )


def download_file(bucket_name, object_key, file_path):
    """
    Download a file from S3 to the local filesystem.

    Args:
        bucket_name: Source S3 bucket name.
        object_key: S3 key of the object to download.
        file_path: Local destination path.
    """
    s3 = get_s3_client()

    s3.download_file(
        bucket_name,
        object_key,
        file_path
    )

    print(
        f"Downloaded s3://{bucket_name}/{object_key} "
        f"to '{file_path}'"
    )


def read_file_content(bucket_name, object_key):
    """
    Read an object's content directly from S3 without saving it to disk.
    """
    s3 = get_s3_client()

    response = s3.get_object(
        Bucket=bucket_name,
        Key=object_key
    )

    content = response["Body"].read().decode("utf-8")

    print(f"\nContent of s3://{bucket_name}/{object_key}:")
    print(content)


def delete_object(bucket_name, object_key):
    """Delete an object from an S3 bucket."""
    s3 = get_s3_client()

    s3.delete_object(
        Bucket=bucket_name,
        Key=object_key
    )

    print(f"Deleted s3://{bucket_name}/{object_key}")


def main():

    # Replace with your actual S3 bucket name
    bucket_name = "aws-mastery-gds-test"

    try:

        # 1. List all S3 buckets in the account
        list_buckets()

        # 2. List all objects inside the specified bucket
        list_objects(bucket_name)

        # # 3. Upload a local file to S3 under the uploads/ prefix
        # upload_file(
        #     bucket_name,
        #     "local_file.txt",
        #     "uploads/local_file.txt"
        # )

        # # 4. Download the uploaded file back to a local path
        # download_file(
        #     bucket_name,
        #     "uploads/local_file.txt",
        #     "downloaded_file.txt"
        # )

        # # 5. Read the file content directly from S3
        # read_file_content(
        #     bucket_name,
        #     "uploads/local_file.txt"
        # )

        # # 6. Clean up - delete the uploaded object from S3
        # delete_object(
        #     bucket_name,
        #     "uploads/local_file.txt"
        # )

    except ClientError as e:

        # Handle AWS-specific errors
        print(
            f"AWS Error: "
            f"{e.response['Error']['Message']}"
        )


if __name__ == "__main__":
    main()
