import pandas as pd
import matplotlib.pyplot as plt

# 解决中文显示问题
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 读取数据
df = pd.read_csv("data/books.csv")

# 再次清洗
df = df.dropna()
df = df.drop_duplicates()

# 价格统计
print("价格统计：")
print(df["价格"].describe())

# 评分数量统计
rating_count = df["评分"].value_counts()
print("\n评分分布：")
print(rating_count)

# 价格分布直方图
plt.figure(figsize=(10, 6))
plt.hist(df["价格"], bins=20, color="#4C78A8", edgecolor="white")
plt.title("图书价格分布")
plt.xlabel("价格（英镑）")
plt.ylabel("图书数量")
plt.tight_layout()
plt.savefig("data/price_distribution.png", dpi=300)
plt.show()

# 评分分布柱状图
plt.figure(figsize=(10, 6))
rating_count.plot(kind="bar", color="#F58518")
plt.title("图书评分分布")
plt.xlabel("评分")
plt.ylabel("图书数量")
plt.tight_layout()
plt.savefig("data/rating_distribution.png", dpi=300)
plt.show()
