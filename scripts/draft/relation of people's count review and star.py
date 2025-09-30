import pandas as pd
import pymysql as sql

#連接SQL
conn = sql.connect(
    user='root',
    host='localhost',
    passwd='1231',
    database='coffeeking'
)

#取出relation of people's count review and star
query_review_star = f'''
select
b.stars,
count(r.useful) as useful_count,
count(r.cool) as cool_count,
count(r.funny) as funny_count,
b.name
from review r
left join business b on b.business_id = r.business_id
where categories like '%coffee%'
group by b.name, b.stars
order by b.stars desc;
'''
df1 = pd.read_sql(query_review_star, conn)
#輸入輸出位置
df1.to_csv(r"Path/relation of people's count review and star.csv", index=False)