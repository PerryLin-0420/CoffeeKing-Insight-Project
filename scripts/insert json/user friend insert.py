import pymysql as sql
import json

# MySQL 連線
conn = sql.connect(
    user='root',
    password='1231',
    host='localhost',
    database='coffeeking',
    autocommit=False  # 使用手動 commit
)
cur = conn.cursor()

# JSON 檔案
user_json = r'E:/SQL/coursera_data_analysis_project/json/yelp_academic_dataset_user.json'

# 批次大小設定
BATCH_SIZE = 1000
batch_data = []

with open(user_json, encoding='utf-8') as f:
    for idx, line in enumerate(f, 1):
        data = json.loads(line)
        user_id = data['user_id']

        # 取 friends 字串，去除空白後分割
        friend_str = data.get('friends', "")
        if friend_str:
            friends = [fid.strip() for fid in friend_str.split(',') if fid.strip()]
            for friend_id in friends:
                batch_data.append((user_id, friend_id))

        # 每 BATCH_SIZE 筆就執行一次 insert
        if idx % BATCH_SIZE == 0:
            try:
                cur.executemany(
                    "INSERT IGNORE INTO user_friend (user_id, friend_id) VALUES (%s, %s)",
                    batch_data
                )
                conn.commit()
                batch_data = []  # 清空 batch
                print(f"{idx} lines processed and inserted.")
            except Exception as e:
                print(f"Error on batch ending at line {idx}: {e}")
                conn.rollback()
                batch_data = []

# 最後剩下沒滿 batch 的資料
if batch_data:
    try:
        cur.executemany(
            "INSERT IGNORE INTO user_friend (user_id, friend_id) VALUES (%s, %s)",
            batch_data
        )
        conn.commit()
        print(f"Final batch inserted, total lines: {idx}")
    except Exception as e:
        print(f"Error on final batch: {e}")
        conn.rollback()

cur.close()
conn.close()
