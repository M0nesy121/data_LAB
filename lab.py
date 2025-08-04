import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('data/stock_data.csv', parse_dates=['date'])

print("缺失性检查")
print(data.isnull().sum())

print("\n数据的基本统计量")
print(data.describe())

data['daily_return'] = data['close'].pct_change()

plt.figure(figsize=(10, 6))
plt.plot(data['date'], data['close'], marker='o', linestyle='-', color='b', label='Close Price')
plt.title('Stock Close Price Over Time')
plt.xlabel('Date')
plt.ylabel('Close Price')
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()

# 6. 可视化：绘制每日涨跌幅的分布
plt.figure(figsize=(8, 6))
sns.histplot(data['daily_return'].dropna(), kde=True, color='g')
plt.title('Daily Return Distribution')
plt.xlabel('Daily Return')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

# 7. 数据探索：查看相关性
correlation = data[['open', 'high', 'low', 'close', 'volume']].corr()
print("\n相关性矩阵:")
print(correlation)

# 8. 可视化：绘制相关性热力图
plt.figure(figsize=(8, 6))
sns.heatmap(correlation, annot=True, cmap='coolwarm', fmt='.2f', cbar=True)
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.show()

