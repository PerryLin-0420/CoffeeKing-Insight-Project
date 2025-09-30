import pandas as pd
import pymysql as sql
import matplotlib.pyplot as plt
import seaborn as sns

#連接SQL
conn = sql.connect(
    user='root',
    host='localhost',
    passwd='1231',
    database='coffeeking'
)

#取stars
query_user_median = f'''
select
u.user_id,
r.stars
from review r
join business b on b.business_id = r.business_id
join user u on u.user_id = r.user_id
where b.categories like '%coffee%'
;
'''
#計算中位數
df_user_median = pd.read_sql(query_user_median, conn)
df_median= df_user_median.groupby('user_id')['stars'].agg(
    median_star = 'median'
).reset_index()


#取出以朋友數量排名的使用者資訊
query_user_stars = f'''
select 
u.user_id,
u.name,
avg(u.friends_count) as friends,
avg(u.fans) as fans,
u.review_count,
stddev(r.stars) as standard_deviation_stars
from user u
join review r on r.user_id = u.user_id
join business b on b.business_id = r.business_id
where b.categories like '%coffee%'
group by u.user_id
order by u.friends_count desc
;
'''

df_user_stars = pd.read_sql(query_user_stars, conn)

#將中位數併進table

df_merge = pd.merge(df_user_stars,df_median, on='user_id', how= 'left').drop(columns='user_id')
#輸入輸出位置
df_merge.to_csv(r'Path/top user extreme analysis.csv',index=False)
