#Import packages 
import pandas as pd 
import sqlite3
from io import StringIO 
import queries 
import sqlalchemy
import os 

# import sqlite3 data 
history_df = pd.read_csv(r'C:\Users\emily\Desktop\DATA215\game data\history.csv')

#create s3 client 
s3_client = queries.create_client() 
#import s3 data 
ach_df = pd.read_csv(StringIO(queries.get_obj(s3_client , 'gaming_data/achievements.csv')))

#sqlalchemy creds
sql_user = os.environ.get('SQL_USER') 
sql_pwd = os.environ.get('SQL_PWD') 

#create  sql alchemy connection 
conn = sqlalchemy.create_engine(
f"mssql+pyodbc://{sql_user}:{sql_pwd}@"
"svc-data215.database.windows.net:1433/svc_sql_db"
"?driver=ODBC+Driver+18+for+SQL+Server"
"&Encrypt=yes"
"&TrustServerCertificate=no"
"&Connection+Timeout=30")

#get data from sqlalchemy 
players_query = """
SELECT * 
FROM players 
"""

games_query = """
SELECT * 
FROM games 
"""
#create dfs 
players_df = pd.read_sql(players_query, conn)
games_df = pd.read_sql(games_query, conn)

# Start of data merging

# merging history and achievement dataframes 
ach_hist_df = ach_df.merge(history_df , on = 'achievementid' ) 

# merging player data 
player_merged_df = ach_hist_df.merge(players_df , on = 'playerid' ) 

#final merge with games data
gaming_df = player_merged_df.merge(games_df , on = 'gameid' ) 

#print gaming_df.head() 
print(gaming_df.head()) 


