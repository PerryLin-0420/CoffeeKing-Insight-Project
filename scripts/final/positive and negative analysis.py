import pandas as pd

# 讀取 CSV
positive = pd.read_csv("Path/top_positive_keywords.csv")  # columns: word, weight
negative = pd.read_csv("Path/top_negative_keywords.csv")  # columns: word, weight

# 找出交集詞
common_words = set(positive['word']).intersection(set(negative['word']))
print(f"共有 {len(common_words)} 個詞同時出現在正負詞表中")

# 過濾交集詞
positive_common = positive[positive['word'].isin(common_words)].set_index('word')
negative_common = negative[negative['word'].isin(common_words)].set_index('word')

# 合併正負權重
cross_df = positive_common.join(negative_common, lsuffix='_pos', rsuffix='_neg')

# 計算正負比例
cross_df['ratio_pos_neg'] = cross_df['weight_pos'] / cross_df['weight_neg']

# 重設索引方便輸出
cross_df = cross_df.reset_index()

# 排序，可以按正向權重或比值排序
cross_df = cross_df.sort_values(by='weight_pos', ascending=False)

# 輸入輸出位置
cross_df.to_csv("Path/positive_negative_common.csv", index=False)

print(cross_df.head(10))
