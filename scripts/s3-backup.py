import os
import sys
import boto3

SOURCE_DIR = "/var/log/nginx/old_logs"
BUCKET_NAME = "sysadmin-box-541099637062-541099637062-ap-south-1-an"
REGION = "ap-south-1"

def upload_logs():
    if not os.path.isdir(SOURCE_DIR):
        raise FileNotFoundError(f"Directory not found: {SOURCE_DIR}")

    s3 = boto3.client("s3", region_name=REGION)
    files = [
        name for name in os.listdir(SOURCE_DIR)
        if name.endswith(".gz")
        and os.path.isfile(os.path.join(SOURCE_DIR, name))
    ]

    if not files:
        print("No compressed logs available for upload.")
        return

    failures = 0

    for filename in files:
        path = os.path.join(SOURCE_DIR, filename)
        key = f"backups/{filename}"

        try:
            print(f"Uploading {filename}...")
            s3.upload_file(
                path,
                BUCKET_NAME,
                key,
                ExtraArgs={"ServerSideEncryption": "AES256"}
            )
            print(f"Uploaded successfully: {key}")
        except Exception as error:
            failures += 1
            print(f"FAILED: {filename}: {error}")

    if failures:
        raise RuntimeError(f"{failures} upload(s) failed.")

if __name__ == "__main__":
    try:
        upload_logs()
    except Exception as error:
        print(f"Backup failed: {error}")
        sys.exit(1)
