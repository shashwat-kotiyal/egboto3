import boto3 

s3=boto3.client('s3')
s3.meta.client.upload_file(r'llistuser.py', 'my_bucket', 's3_file.txt') 

