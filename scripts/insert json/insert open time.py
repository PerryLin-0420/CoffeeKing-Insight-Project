import json
import mysql.connector

#資料庫連接
conn = mysql.connector.connect(
        user = 'root', #本地端預設
        password = '???', #輸入密碼
        host = 'localhost', #本地端預設
        database = 'coffeeking' #輸入database名稱
)

#連接操作
cursor = conn.cursor()

#更改時間格式
def revise_time_formate(time_range):
    try:
        open_str, close_str = time_range.split('-')

        def fix_time(t):
            parts = t.split(':')
            hour = int(parts[0])
            min = int(parts[1]) if len(parts) > 1 else 0
            return f"{hour:02d}:{min:02d}:00"
        return fix_time(open_str),fix_time(close_str)

    except Exception: #若都沒有時間則還傳none
        return None, None

#讀取business.json準備拆出店家營業時間(依儲存位置輸入路徑)
businesses = []
with open(r"路徑/json example/yelp_academic_dataset_business.json", encoding= 'utf-8') as f:
    for line in f:
        businesses.append(json.loads(line))

#資料書量，拆批讀取
chunk_size  = 5000
counter = 0
for biz in businesses:
    business_id = biz["business_id"]
    hours = biz.get("hours", {})
    if not isinstance(hours, dict):
        hours = {}

    for day, time_range in hours.items():
        open_time, close_time = revise_time_formate(time_range)

        if open_time =='00:00:00' and close_time == '00:00:00':
            open_time, close_time = None, None

        sql = """
            INSERT INTO business_time (business_id, day, open_time, close_time)
            VALUES (%s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE open_time=VALUES(open_time), close_time=VALUES(close_time)
        """
        cursor.execute(sql, (business_id, day, open_time, close_time))
        counter += 1

        # 每 chunk_size 筆 commit 一次
        if counter % chunk_size == 0:
            conn.commit()

# 最後剩餘的沒 commit 的再 commit
conn.commit()