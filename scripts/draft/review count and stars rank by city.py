import pandas as pd
import pymysql  as sql

#連接SQL
conn =  sql.connect(
    user= 'root',
    passwd= '1231',
    database= 'coffeeking',
    host= 'localhost'
)
# 取出state, stars, review count排名
query_state = f'''
select
state,
count(business_id) as total_coffee_shops,
sum(review_count) as total_reviews,
avg(stars) as average_stars
from business
where categories like '%coffee%'
group by state
order by total_coffee_shops desc;
'''
# 取出前20% state，預備匯入下一個SQL做分析
state_data = pd.read_sql(query_state, conn)

top_20_state = state_data.head(int(len(state_data)*0.2))['state'].tolist()
top_20_list_sql = []
for s in top_20_state:
    top_20_list_sql.append(f"'{s}'")
top_20_list_sql = ",".join(top_20_list_sql)

# 城市排名
query_coffee_shop = f'''
select
b.state,
b.city,
count(distinct b.business_id) as total_coffee_shops,
avg(r.stars) as average_star,
count(*) as review_count
from review r 
left join business b on b.business_id = r.business_id
where categories like '%coffee%'
and b.state in({top_20_list_sql})
group by b.state,b.city
having review_count>50
order by average_star;
'''
city_data = pd.read_sql(query_coffee_shop, conn)
#輸入位置
state_data.to_csv(r'Path/all state coffee shops status.csv', index=False)
city_data.to_csv(r'Path/top 20% states.csv', index=False)

conn.close()
