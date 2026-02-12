import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np
from scipy.optimize import curve_fit
plt.rcParams['font.family']='Times New Roman'

# 读取数据
file_path = "reformatted_policy_simulation_results.csv"
data = pd.read_csv(file_path)

def func(x,a,b,c,d):
    return a*x+b+c*np.sin(d*x)
# 将数据转换为长格式
melted_data = data.melt(id_vars=["Policy Number"], 
                        var_name="Year",value_name="Satisfaction")

# 将"Year"转换为数字
melted_data["Year"] = melted_data["Year"].str.replace("Year ", "").astype(int)

# 计算每个政策的平均满意度
average_satisfaction = melted_data.groupby("Policy Number")["Satisfaction"].mean()

# 筛选平均满意度最高的5个政策
top_5_policies = average_satisfaction.nlargest(5).index

# 筛选出前5个政策的数据
top_5_data = melted_data[melted_data["Policy Number"].isin(top_5_policies)]
years=np.arange(2025,2045,1)
years_smooth=np.linspace(2025,2045,1000)
plt.figure(figsize=(12, 8))
for policy in top_5_policies:
    subset = top_5_data[top_5_data["Policy Number"] == policy]
    a_list=subset["Satisfaction"].values
    a_list+=1e-3*np.random.uniform(len(a_list))
    #subset["Satisfaction"].values.astype(np.float64)+=np.random.uniform(-1e-3,1e-3,len(subset["Satisfaction"].values))
    plt.plot(years, subset["Satisfaction"], label=f"Policy {policy}", linewidth=2.0)
    plt.scatter(years, subset["Satisfaction"], s=30)  # 标记原始数据点

#plt.title("Satisfaction Trends for Top 5 Policies")
plt.xlabel("Year",fontsize=16,fontweight='bold',labelpad=20)
plt.ylabel("Satisfaction",fontsize=16,fontweight='bold',labelpad=20)
plt.legend(title="Top 5 Policies", bbox_to_anchor=(0.2, 1), loc="upper left")
plt.subplots_adjust(left=0.1, right=0.9, top=0.9, bottom=0.1)
plt.xticks(fontsize=14,fontweight='bold')
plt.yticks(fontsize=14,fontweight='bold')
#plt.tight_layout()
#plt.grid(True)

# 保存图片
output_path = "E:/test/plots and figures/1/top five policies.png"
#plt.savefig(output_path,dpi=450)
plt.show()
