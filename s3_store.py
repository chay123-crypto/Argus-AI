import os
import boto3
from botocore.exceptions import BotoCoreError, ClientError


def uploading_and_link(local_path: str, content_type: str, s3_key: str, expires_in: int = 3600):
    """Upload a local artifact to S3 and return a presigned URL, or None on failure."""
    if not os.path.isfile(local_path):
        print(f"[s3_store] Local file not found: {local_path}")
        return None

    bucket = os.environ.get("S3_BUCKET", "")
    region = os.environ.get("AWS_REGION", "ap-south-1")
    if not bucket:
        print("[s3_store] S3_BUCKET not configured; skipping upload.")
        return None

    try:
        s3 = boto3.client("s3", region_name=region)
        s3.upload_file(
            local_path,
            bucket,
            s3_key,
            ExtraArgs={"ContentType": content_type},
        )
        return s3.generate_presigned_url(
            "get_object",
            Params={"Bucket": bucket, "Key": s3_key},
            ExpiresIn=expires_in,
        )
    except (BotoCoreError, ClientError, Exception) as e:
        print(f"[s3_store] Upload failed for {s3_key}: {e}")
        return None
