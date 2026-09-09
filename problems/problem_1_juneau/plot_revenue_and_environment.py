import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from scipy.stats import t
import seaborn as sns
from matplotlib.colors import LinearSegmentedColormap

# 假设数据已经读取
CASE_DIR = Path(__file__).resolve().parent
file1 = CASE_DIR / "juneau_historical.csv"
d1 = pd.read_csv(file1)
plt.rcParams['font.family']='Times New Roman'
Nv = d1["Visitor Numbers (People)"].values
Tv = d1["Tax Rate (%)"].values / 100
C_inf = d1["Infrastructure Investment (USD)"].values
C_env = d1["Infrastructure Investment (USD)"].values
R = d1["Annual Revenue"].values
G=d1["Glacier Melting (Cubic Km)"].values

# 财政收入的函数
def revenue_function(Tv, Nv, C_inf, C_env, a, b):
    return b * (1 + Tv) * Nv * np.exp(-a * Tv**2) - C_inf - C_env

# 固定参数 a 和 b
a = 0.01
b = 259

# 计算拟合值
y_fit = revenue_function(Tv, Nv, C_inf, C_env, a, b)

# 计算置信区间
alpha = 0.05  # 95% 置信水平
dof = len(R) - 1  # 自由度
t_val = t.ppf(1 - alpha / 2, dof)  # t 分布的临界值

# 残差和预测值方差
residuals = R - y_fit
residual_var = np.var(residuals, ddof=1)  # 残差方差
pred_var = residual_var + np.mean(residuals**2)  # 总预测值方差
ci_lower = y_fit - t_val * np.sqrt(pred_var)
ci_upper = y_fit + t_val * np.sqrt(pred_var)

# 绘图
years = np.arange(2005, 2025)  # 横坐标年份

plt.figure(figsize=(12, 8))

# 绘制原始数据点
plt.scatter(years, R, color='#939DEB', label='Original Data (Annual Revenue)',marker="o", s=50)

# 绘制拟合数据
plt.plot(years, y_fit, label='Fitted Data (Revenue Function)', color='#FE6E7F', linewidth=2)

# 绘制置信区间
plt.fill_between(years, ci_lower, ci_upper, color='gray', alpha=0.3, label='Confidence Interval (95%)')

# 设置图表标题和标签
#plt.title("Annual Revenue with Confidence Intervals",color='green')
plt.xlabel("Year",fontsize=16,fontweight='bold',labelpad=20)
plt.ylabel("Annual Revenue (USD)",fontsize=16,fontweight='bold',labelpad=20)
plt.xticks(np.arange(2005,2030,5),fontsize=14,fontweight='bold')
plt.yticks(fontweight='bold')
plt.legend(frameon=False)

#plt.grid(True)
#plt.show()
plt.savefig(CASE_DIR / "revenue_fit.png",dpi=450)


#公式2
Co2=d1["Environmental Investment (USD)"].values
#print(Co2)

def evaluation(C_env,Nv,A,B,gamma1):
    return A*(C_env/Nv)**gamma1+B
gamma1=-0.25
A1=2500000
B1=30000
y2_fit=11.3*evaluation(C_env,A1,B1,Nv,gamma1)
#print((y2_fit-Co2)/Co2)

A2=5e8
B2=1e8
gamma2=-0.25
G_fit=evaluation(C_env,Nv,A2,B2,gamma2)

# 绘制残差分析图
residuals = (y2_fit - Co2)/np.max(Co2)  # 计算残差
plt.figure(figsize=(12, 8))
plt.scatter(years, residuals, color='#7E88DD',alpha=1,marker="o",s=100)
#plt.title('Residual Analysis', fontsize=14)
plt.axhline(y=0.05, color='#68677A', linestyle='--', label='Upper Bound (0.05)',linewidth=2)
plt.axhline(y=-0.05, color='#68677A', linestyle='--', label='Lower Bound (-0.05)',linewidth=2)
plt.axhline(y=0, color='black', linestyle='-', label='Zero Line')
plt.xlabel('Infrastructure Investment (USD)', fontsize=16,fontweight='bold',labelpad=20)
plt.ylabel('Residuals', fontsize=16,fontweight='bold',labelpad=20)
plt.xticks(fontweight='bold')
plt.yticks(fontweight='bold')
plt.legend(frameon=False)
#plt.show()
plt.savefig(CASE_DIR / "co2_fit_residuals.png",dpi=450)

# 绘制热力图，显示变量之间的相关性
variables = pd.DataFrame({
    'C_env': C_env,
    'Nv': Nv,
    'y2_fit': y2_fit
})

# 计算相关性矩阵
correlation_matrix = variables.corr()

# 绘制热力图
plt.figure(figsize=(8, 6))

start_color = (253/256,169/256,116/256)  
end_color = (246/256,138/256,138/256)    

# 生成线性渐变的 colormap
colors = [start_color, end_color]
c_map = LinearSegmentedColormap.from_list("custom_cmap", colors, N=256)
sns.heatmap(correlation_matrix, annot=True, cmap=c_map, fmt='.2f', annot_kws={"size": 14, "weight": "bold"})
#plt.title('Correlation Heatmap for CO2 simulations', fontsize=14)

plt.tight_layout()
plt.xticks(fontsize=12,fontweight='bold')
plt.yticks(fontsize=12,fontweight='bold')
#plt.show()
plt.savefig(CASE_DIR / "co2_correlation_heatmap.png",dpi=450)
print("saving success!")
