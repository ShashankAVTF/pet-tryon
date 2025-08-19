import boto3
from app.config import AWS_ACCESS_KEY, AWS_SECRET_KEY, AWS_BUCKET_NAME, AWS_REGION
from botocore.client import Config
import uuid

s3= boto3.client(
    "s3",
    aws_access_key_id= AWS_ACCESS_KEY, 
    aws_secert_access_key= AWS_SECRET_KEY,
    region_name= AWS_REGION,
    config= Config(Signature_version= "s3v4")
)

def upload_file(file_bytes, filename, content_type):
    key= f"uploads/{uuid.uuid4()}_(filename)"
    s3.put_object(
        Bucket= AWS_BUCKET_NAME,
        Key= key, 
        Body= file_bytes,
        Content= content_type
    )
    return f"https://{AWS_BUCKET_NAME}.s3.{AWS_REGION}.amazonaws.com/{key}"