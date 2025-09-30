import pymysql as sql
import pandas as pd

#連接SQL
conn = sql.connect(
    user='root',
    password='???', #輸入密碼
    host='localhost',
    database='coffeeking'
)

#取出前20%評論咖啡廳
query_top20_review_count = f'''
select
business_id,
review_count
from business
where categories like '%coffee%'
order by review_count desc
;
'''
#分離出user_id，包裝成可以進入到SQL條件的list
review_count_data = pd.read_sql(query_top20_review_count, conn)
top20_review_count_list = review_count_data.head(int(len(review_count_data)*0.2))['business_id'].tolist()
top20_list=[]
for id in top20_review_count_list:
    top20_list.append(f"'{id}'")
top20_list = ",".join(top20_list)

#取出咖啡廳名稱及營業時間觀表
query_open_time = f'''
select
b.`name`,
b.review_count,
    SUM(
        CASE
            WHEN bt.close_time < bt.open_time
            THEN TIME_TO_SEC(TIMEDIFF(ADDTIME(bt.close_time, '24:00:00'), bt.open_time))
            ELSE TIME_TO_SEC(TIMEDIFF(bt.close_time, bt.open_time))
        END
    ) AS week_open_time
from business_time bt
join business b on b.business_id =  bt.business_id
where b.business_id in ({top20_list}) and bt.day in ('Sunday','Saturday')
group by b.business_id
ORDER BY week_open_time desc;

'''
query_data = pd.read_sql(query_open_time, conn)
#輸入輸出位置
query_data.to_csv(r"Path/weekend open time and review count relationship(weekend).csv", index=False)