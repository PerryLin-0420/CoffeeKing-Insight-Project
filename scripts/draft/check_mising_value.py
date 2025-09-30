import pandas as pd
from sqlalchemy import create_engine, text

file_path = r'E:/SQL/coursera_data_analysis_project/yelp_academic_dataset_review.json'
chunksize = 50000  # 每次讀取 10 萬行，可依記憶體調整

missing_user_ids = set()  # 用來存找不到的 user_id
user_ids_set = set()  # 先把 user table 的 user_id 全部放進 set

# 假設你已經有 user table 的 user_id
# 這裡範例是從 SQL 查出來
from sqlalchemy import create_engine

engine = create_engine('mysql+pymysql://root:1231@localhost:3306/coffeeking')
with engine.connect() as conn:
    result = conn.execute(text("SELECT user_id FROM user"))
    user_ids_set = set([row[0] for row in result.fetchall()])

# 分塊讀取 review.json
for chunk in pd.read_json(file_path, lines=True, chunksize=chunksize):
    # 找出 review.user_id 不在 user table 的
    missing = set(chunk['user_id']) - user_ids_set
    missing_user_ids.update(missing)

print("Missing user_ids:", missing_user_ids)
print("Total missing:", len(missing_user_ids))
