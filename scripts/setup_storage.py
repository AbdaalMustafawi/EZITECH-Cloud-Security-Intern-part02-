import subprocess
import time
import requests
import boto3
from datetime import datetime

# Bucket names
BUCKETS = [
    "delivery-records",
    "audit-logs"
]

CONTAINER_NAME = "PureDrop"
IMAGE = "localstack/localstack:2026.11.1"
ENDPOINT = "http://localhost:4566"

# Creating and starting LocalStack
print("Creating and starting LocalStack...")

subprocess.run([
    "docker", "run", "-d",
    "--name", CONTAINER_NAME,
    "-p", "127.0.0.1:4566:4566",
    "-e", "LOCALSTACK_AUTH_TOKEN",
    "-e", "PERSISTENCE=1",
    "-v", "localstack-data:/var/lib/localstack",
    IMAGE
], check=True)

# Wait for LocalStack to become healthy
print("Waiting for LocalStack to become ready...")


for attempt in range(15):  
    try:
        response = requests.get(
            f"{ENDPOINT}/_localstack/health",
            timeout=10
        )

        if response.status_code == 200:
            print("LocalStack is running and ready!")
            break

    except requests.RequestException:
        pass

    time.sleep(2)

else:
    raise RuntimeError("LocalStack did not become ready.")


# Connect to LocalStack S3
s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test",
    region_name="us-east-1"
)

# Create both buckets
for bucket in BUCKETS:
    s3.create_bucket(Bucket=bucket)
    print(f"Created bucket: {bucket}")

print("Bucket setup completed.")

# Upload existing delivery records
delivery_file = "delivery_records.csv"

s3.upload_file(
    delivery_file,
    "delivery-records",
    "delivery_records.csv"
)

print("Delivery records uploaded successfully.")

# Generate audit log
audit_file = "audit_log.txt"

with open(audit_file, "w") as file:
    file.write("PureDrop Audit Log\n")
    file.write("==================\n")
    file.write(f"Date and Time: {datetime.now()}\n")
    file.write("Created bucket: delivery-records\n")
    file.write("Created bucket: audit-logs\n")
    file.write("Generated delivery sample data.\n")
    file.write("Uploaded delivery_records.csv to delivery-records.\n")
    file.write("Prepared audit log for upload.\n")

# Upload audit log
s3.upload_file(
    audit_file,
    "audit-logs",
    "audit_log.txt"
)

print("Audit log uploaded successfully.")

print("PureDrop storage setup completed.")
