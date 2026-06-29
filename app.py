import boto3

# S3 Client
s3 = boto3.client("s3")

# Bucket Name
bucket_name = "gungungoyal0511-demo-2026"

# Local CSV File
file_name = "students.csv"

# Upload File
s3.upload_file(file_name, bucket_name, file_name)

print("✅ students.csv uploaded successfully!")