import pandas as pd
import pymysql as sql
import matplotlib.pyplot as plt
import seaborn as sns

#SQL連接
conn = sql.connect(
    user='root', #預設本地端
    host='localhost', #預設本地端
    passwd='???', #輸入密碼
    database='coffeeking' #輸入database
)

#取得stars, state, city統整資料
query_star_area = f'''
select 
r.stars,
b.state,
b.city
from review r
join business b on b.business_id = r.business_id
where categories like '%coffee%'
;
'''

df1 = pd.read_sql(query_star_area, conn)

#劃出箱型圖(以state為基準聚合)
sns.boxplot(x="state", y="stars", data=df1)

plt.title("Distribution of Stars by State")
plt.show()