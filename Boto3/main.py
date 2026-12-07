from typing import TYPE_CHECKING
import boto3
from botocore.exceptions import BotoCoreError, ClientError

if TYPE_CHECKING:
    from mypy_boto3_s3.client import S3Client


def list_s3_buckets() -> list[str]:
    s3_client: S3Client = boto3.client("s3")
    response = s3_client.list_buckets()
    return [
        name
        for bucket in response.get("Buckets", [])
        if (name := bucket.get("Name")) is not None
    ]


if __name__ == "__main__":
    try:
        buckets = list_s3_buckets()
        if not buckets:
            print("Connected to AWS, but you have 0 S3 buckets.")
        else:
            print("Your S3 Buckets:")
            for name in buckets:
                print(f"- {name}")
    except (BotoCoreError, ClientError) as exc:
        print(f"Failed to list S3 buckets: {exc}")
