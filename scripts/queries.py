#import packages
import boto3
import os 

#AWS credentials 
aws_access_key = os.environ.get('AWS_ACCESS_KEY') 
aws_secret_key = os.environ.get('AWS_SECRET_KEY') 
aws_bucket = os.environ.get('AWS_BUCKET') 
region = 'us-east-2'

#create client
def create_client(): 
    s3_client = boto3.client('s3' , aws_access_key_id = aws_access_key , aws_secret_access_key = aws_secret_key , region_name = region)
    return s3_client 

def get_obj(client, key):
    #read data 
    obj = client.get_object(Bucket = aws_bucket , Key = key) 
    data = obj['Body'].read().decode('utf-8')
    return data

# queries 
class history_config:
    """
    Class for constructing queries on the history db
    """
    def __init__ (self):
        """
        The function contain the query for pulling everything from the table history_data
        """
        self.history_query = (f""
        f"SELECT * "
        f"FROM history_data ") 