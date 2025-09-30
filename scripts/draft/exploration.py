import pandas as pd
import mysql.connector
import pymysql as ps
import os

folder_path = r'E:\SQL\coursera_data_analysis_project'

# MySQL 設定連線
conn = mysql.connector.connect(
    user = 'root',
    password = '1231',
    host = 'localhost',
    port = 3306,
    database = 'coffeeking'
)

table_name = 'business'

data  = pd.read_sql(f"SELECT * FROM {table_name}",conn)


print("First 5 rows of the table:")
print(data.head())


print("\nSummary statistics of the table:")
print(data.describe(include='all'))


print("\nColumn information:")
print(data.info())


conn.close()



