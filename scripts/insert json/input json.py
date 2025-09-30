import pandas as pd
import pymysql as ps
import os
from sqlalchemy import create_engine
import glob
import json

#全部轉成文字
def clean_dataframe(dt):
    for col in dt.columns:
        # 把dict轉成JSON string
        if dt[col].apply(lambda x: isinstance(x, dict)).any():
            dt[col] = dt[col].apply(lambda x: json.dumps(x) if isinstance(x, dict) else x)
        # 把list轉成JSON string
        elif dt[col].apply(lambda x: isinstance(x, list)).any():
            dt[col] = dt[col].apply(lambda x: json.dumps(x) if isinstance(x, list) else x)

        # check-in 的 date 欄位做成多列
        if col == 'date':
            dt[col] = dt[col].astype(str)
            if dt[col].str.contains(',').any():
                dt[col] = dt[col].str.split(',')
                dt = dt.explode(col).reset_index(drop=True)

    # 🔹 friends數量轉成friends_count
    if "friends" in dt.columns:
        dt["friends_count"] = dt["friends"].apply(
            lambda x: len(x.split(",")) if isinstance(x, str) and x.strip() != "" else 0
        )
        dt.drop(columns=["friends"], inplace=True)  # 不存原欄位

    # 🔹 elite → elite_count
    if "elite" in dt.columns:
        dt["elite_count"] = dt["elite"].apply(
            lambda x: len(x.split(",")) if isinstance(x, str) and x.strip() != "" else 0
        )            
        dt.drop(columns=["elite"], inplace=True)  # 不存原欄位

    return dt


def load_json_in_chunks(file, table_name, engine, chunksize=5000):
    filesize = os.path.getsize(file) / (1024*1024)  # MB

    #分批讀取 JSON 檔，避免 MemoryError

    i = 0
    for chunk in pd.read_json(file, lines=True, chunksize=chunksize):
        chunk = clean_dataframe(chunk)

        # append：分批塞進 MySQL
        chunk.to_sql(name=table_name, con=engine, if_exists='append', index=False)

        i += 1
        print(f"{table_name} - Inserted chunk {i} ({i*chunksize} rows, file ~{filesize:.1f} MB)")

# MySQL 設定連線
user = 'root' #預設是本地端
password = '???' #輸入密碼
host = 'localhost' #預設是本地端
port = 3306 #預設值
database = 'coffeeking' #database名稱

# 連接 MySQL，不指定資料庫，用來檢查或建立(建議先建立做schema設定)
conn = ps.connect(host=host, user=user, passwd=password, port=port)
cursor = conn.cursor()
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database};")
conn.commit()
cursor.close()
conn.close()

# 用 SQLAlchemy 連接到剛建立的資料庫(或是已存在的資料庫)
engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}")

json_files = glob.glob('E:\SQL\coursera_data_analysis_project\*.json')

for file in json_files:
    raw_table_name = os.path.splitext(os.path.basename(file))[0]
    table_name = raw_table_name.split('_')[-1]

    load_json_in_chunks(file, table_name, engine, chunksize=5000)

    print(f'{table_name}insert 成功')