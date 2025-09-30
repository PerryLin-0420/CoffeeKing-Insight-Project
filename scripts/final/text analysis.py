import pandas as pd
import pymysql as sql
from collections import Counter
import re

# 連線SQL
conn = sql.connect(
    user='root',
    password='???',
    host='localhost',
    database='coffeeking'
)

# 讀取評論文字與評分
query = "SELECT text, stars FROM review"
df = pd.read_sql(query, conn)

# 填補空值
df['text'] = df['text'].fillna("")

# 分組
positive_reviews = df[df['stars'] >= 4]['text'].tolist()
negative_reviews = df[df['stars'] <= 2]['text'].tolist()

# 英文停用詞列表
stopwords = set([
    'a','an','the','and','or','but','if','while','with','of','for','to','in','on',
    'at','by','from','is','am','are','was','were','be','been','being','have','has','had',
    'do','does','did','will','would','shall','should','may','might','can','could','i','you','he','she','it','we','they'
])

def get_top_words(docs, topN=50):
    all_words = []
    for doc in docs:
        # 小寫化 & 只保留字母
        words = re.findall(r'\b[a-z]+\b', doc.lower())
        # 過濾停用詞
        words = [w for w in words if w not in stopwords]
        all_words.extend(words)
    counter = Counter(all_words)
    top_words = counter.most_common(topN)
    return pd.DataFrame(top_words, columns=['word','count'])

top_pos = get_top_words(positive_reviews, topN=50)
top_neg = get_top_words(negative_reviews, topN=50)
#輸入輸出位置
top_pos.to_csv("Path/top_positive_words.csv", index=False)
top_neg.to_csv("Path/top_negative_words.csv", index=False)
