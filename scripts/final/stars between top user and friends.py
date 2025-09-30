import pymysql as sql
import pandas as pd

# 連接SQL
conn = sql.connect(
    user='root',
    host='localhost',
    password='1231',
    database='coffeeking'
)

#取 Top  User
query_users = '''
SELECT user_id
FROM user
ORDER BY friends_count DESC
; 
'''
df_users = pd.read_sql(query_users, conn)
#分離出前20%使用者至list
top_user_list = df_users['user_id'].head(int(len(df_users)*0.2)).tolist()


#取每個 User 的 review + 朋友平均分
query_reviews = f"""
SELECT 
    r.user_id,
    r.business_id,
    r.stars AS top_user_star,
    (
        SELECT AVG(r2.stars)
        FROM review r2
        JOIN user_friend uf ON r2.user_id = uf.friend_id
        WHERE uf.user_id = r.user_id
          AND r2.business_id = r.business_id
    ) AS friends_avg_star
FROM review r
WHERE r.user_id IN ({','.join(f"'{uid}'" for uid in top_user_list)})
  AND r.business_id IN (
      SELECT business_id 
      FROM business 
      WHERE categories LIKE '%coffee%'
  );
"""

df_review = pd.read_sql(query_reviews, conn)

#輸入輸出位置
df_review.to_csv("Path/top_users_reviews_with_friends_avg.csv", index=False)
print("CSV saved.")

conn.close()
