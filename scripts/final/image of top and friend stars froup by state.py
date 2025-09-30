import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr, spearmanr


#讀取 top_users_reviews_with_friends_avg.CSV
df = pd.read_csv(r"Path/top_users_reviews_with_friends_avg.csv")

#篩掉缺失值

df = df.dropna(subset=["top_user_star", "friends_avg_star"])


#箱型圖：Top User 星星 vs. 朋友平均星星

plt.figure(figsize=(8,6))
sns.boxplot(x="top_user_star", y="friends_avg_star", data=df)
plt.xlabel("Top User Star")
plt.ylabel("Friends Average Star")
plt.title("Friends Average Star by Top User Star")
plt.show()

#差值分布直方圖

df["diff"] = df["friends_avg_star"] - df["top_user_star"]

plt.figure(figsize=(8,6))
sns.histplot(df["diff"], bins=20, kde=True)
plt.xlabel("Friends Avg Star - Top User Star")
plt.ylabel("Count")
plt.title("Distribution of Star Differences")
plt.show()


#計算相關係數

pearson_corr, pearson_p = pearsonr(df["top_user_star"], df["friends_avg_star"])
spearman_corr, spearman_p = spearmanr(df["top_user_star"], df["friends_avg_star"])

print(f"Pearson correlation: {pearson_corr:.3f}, p-value: {pearson_p:.3f}")
print(f"Spearman correlation: {spearman_corr:.3f}, p-value: {spearman_p:.3f}")
