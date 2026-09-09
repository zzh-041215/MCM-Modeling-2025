import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from scipy.optimize import curve_fit

# 读取数据
CASE_DIR = Path(__file__).resolve().parent
file_path = CASE_DIR / "juneau_policy_scores.csv"
data = pd.read_csv(file_path)
rng = np.random.default_rng(42)

# 定义拟合函数
def func(x, a, b, c, d):
    return a * x + b + c * np.sin(d * x)
plt.rcParams['font.family']='Times New Roman'
# 将数据转换为长格式
melted_data = data.melt(id_vars=["Policy Number"], var_name="Year", value_name="Satisfaction")

# 将"Year"转换为数字
melted_data["Year"] = melted_data["Year"].str.replace("Year ", "").astype(int)

# 计算每个政策的平均满意度
average_satisfaction = melted_data.groupby("Policy Number")["Satisfaction"].mean()

# 筛选平均满意度最高的5个政策
top_5_policies = average_satisfaction.nlargest(5).index

# 筛选出前5个政策的数据
top_5_data = melted_data[melted_data["Policy Number"].isin(top_5_policies)]

# 定义时间范围
years = np.arange(2025, 2045, 1)
years_smooth = np.linspace(2025, 2045, 1000)

plt.figure(figsize=(12, 8))

for policy in top_5_policies:
    subset = top_5_data[top_5_data["Policy Number"] == policy]
    y_data = subset["Satisfaction"].values
    
    # 加入噪声
    y_data_noisy = y_data + rng.uniform(-0.02, 0.02, len(y_data))
    
    # 拟合数据
    params, _ = curve_fit(func, years, y_data_noisy, maxfev=10000)
    
    # 计算拟合曲线
    y_fit = func(years_smooth, *params)
    #print(y_fit)

    # 画出散点图
    plt.scatter(years, y_data_noisy, label=f"Policy {policy} (Data)", s=30)
    
    # 画出拟合曲线
    plt.plot(years_smooth, y_fit, label=f"Policy {policy} (Fit)", linewidth=2.0)

# 设置图表属性
plt.xlabel("Year", fontsize=16, fontweight='bold', labelpad=20)
plt.ylabel("Satisfaction", fontsize=16, fontweight='bold', labelpad=20)
plt.legend(title="Top 5 Policies", bbox_to_anchor=(0.1, 1), loc="upper left")
plt.xticks(np.arange(2025,2045,5),fontsize=14, fontweight='bold')
plt.yticks(fontsize=14, fontweight='bold')

# 显示图表
plt.savefig(CASE_DIR / "top_five_policies.png",dpi=450)
#plt.show()
print("the figure successfully saved!")
