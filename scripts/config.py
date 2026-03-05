#import packages 
import boto3
import os 
import sqlalchemy
from io import StringIO 

#AWS Credentials 
aws_access_key = os.environ.get('AWS_ACCESS_KEY') 
aws_secret_key = os.environ.get('AWS_SECRET_KEY') 
aws_bucket = os.environ.get('AWS_BUCKET') 
region = 'us-east-2'
#SQL Server Creds 
sql_user = os.environ.get('SQL_USER') 
sql_pwd = os.environ.get('SQL_PWD') 

def create_db_conn(database_name):
    if database_name == 'gaming_db':
        conn = sqlalchemy.create_engine(
                        f"mssql+pyodbc://{sql_user}:{sql_pwd}@"
                        "svc-data215.database.windows.net:1433/svc_sql_db"
                        "?driver=ODBC+Driver+18+for+SQL+Server"
                        "&Encrypt=yes"
                        "&TrustServerCertificate=no"
                        "&Connection+Timeout=30")
        return conn  

#Create AWS Client
def create_client(): 
    s3_client = boto3.client('s3' , aws_access_key_id = aws_access_key , aws_secret_access_key = aws_secret_key , region_name = region)
    return s3_client 
#Create AWS resource
def create_resource(): 
    s3_resource = boto3.resource('s3' , aws_access_key_id = aws_access_key , aws_secret_access_key = aws_secret_key , region_name = region)
    return s3_resource 
#Get Object from AWS
def get_obj(client, key):
    #read data 
    obj = client.get_object(Bucket = aws_bucket , Key = key) 
    data = obj['Body'].read().decode('utf-8')
    return data

def put_obj(resource, key, data): 
    csv_buffer = StringIO()
    filename = key 
    data.to_csv(csv_buffer, index = False)
    resource.Object(aws_bucket, filename).put(Body = csv_buffer.getvalue())