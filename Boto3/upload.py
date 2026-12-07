import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")
BUCKET_NAME = "s3-demo-firstone"

# 1. UPLOAD a local file to S3
def upload_file(local_path: str, s3_key: str) -> None:
    try:
        s3.upload_file(local_path, BUCKET_NAME, s3_key)
        print(f"Uploaded '{local_path}' to 's3://{BUCKET_NAME}/{s3_key}'")
    except ClientError as e:
        print(f"Upload failed: {e}")

# 2. LIST files inside the bucket
def list_files(prefix: str = "") -> None:
    response = s3.list_objects_v2(Bucket=BUCKET_NAME, Prefix=prefix)
    contents = response.get("Contents", [])

    if not contents:
        print("Bucket (or prefix) is empty.")
        return

    print(f"Files in '{BUCKET_NAME}':")
    for obj in contents:
        print(f"  - {obj['Key']} ({obj['Size']} bytes)")

# 3. DOWNLOAD a file from S3 to your local machine
def download_file(s3_key: str, local_destination: str) -> None:
    try:
        s3.download_file(BUCKET_NAME, s3_key, local_destination)
        print(f"Downloaded 's3://{BUCKET_NAME}/{s3_key}' to '{local_destination}'")
    except ClientError as e:
        print(f"Download failed: {e}")

if __name__ == "__main__":
    # Create a quick local test file
    with open("hello.txt", "w") as f:
        f.write("Hello from Boto3!")

    # Run the operations
    upload_file("hello.txt", "uploads/hello.txt")
    list_files(prefix="uploads/")
    download_file("uploads/hello.txt", "downloaded_hello.txt")