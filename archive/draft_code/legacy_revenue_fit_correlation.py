import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
from scipy.stats import pearsonr
import matplotlib.pyplot as plt

# 读取 CSV 文件中的历史数据
data_path = r'E:\test\Updated_Historical_Tourism_Data.csv'  # 替换为文件路径
data = pd.read_csv(data_path)

# 提取需要的数据列
Year = data["Year"]  # 年份
T_v = data["Tax Rate (%)"] / 100  # 税率（转换为比例）
N_v = data["Visitor Numbers (People)"]  # 游客数量
C_env = data["Environmental Investment (USD)"]  # 环保投入
C_infra = data["Infrastructure Investment (USD)"]  # 基础设施投入
R_actual = data["Fiscal Revenue (USD)"]  # 实际财政收入

# 定义收入计算公式
def revenue_formula(T_v, N_v, C_env, C_infra, a, b):
    return b * (1 + T_v) * N_v * np.exp(-a * T_v**2) - C_infra - C_env

# 执行曲线拟合
initial_guess = [0.01, 250]  # 初始猜测值 (a, b)
bounds = ([0, 0], [10, 1000])  # 参数范围

popt, pcov = curve_fit(
    lambda vars, a, b: revenue_formula(vars[0], vars[1], vars[2], vars[3], a, b),
    (T_v, N_v, C_env, C_infra), R_actual, p0=initial_guess, bounds=bounds
)

# 提取拟合参数
a_fitted, b_fitted = popt

# 计算拟合的理论收入
R_theoretical = revenue_formula(T_v, N_v, C_env, C_infra, a_fitted, b_fitted)
data["Theoretical Revenue (USD)"] = R_theoretical

# 相关性分析
corr, p_value = pearsonr(R_actual, R_theoretical)

# 打印相关性结果
print(f"Pearson correlation coefficient: {corr}")
print(f"P-value of the correlation: {p_value}")

# 保存更新后的数据
output_path = "E:/test/Theoretical_Revenue_Fitted_with_Correlation.csv"
data.to_csv(output_path, index=False)
print(f"Updated data saved to: {output_path}")

# 绘制散点图和拟合曲线
plt.figure(figsize=(10, 6))
plt.scatter(Year, R_actual, label='Actual Revenue', color='blue', alpha=0.6, marker='o')  # 散点图
plt.plot(Year, revenue_formula(T_v, N_v, C_env, C_infra, a_fitted, b_fitted), label='Fitted Revenue', color='red')  # 拟合曲

# 显示相关系数和 p 值
plt.text(Year.min(), R_actual.max() * 0.95, f"r = {corr:.2f}\nP = {p_value:.2e}", fontsize=12, color='black')

# 添加图例、标题和标签
plt.xlabel('Year', fontsize=12)
plt.ylabel('Fiscal Revenue (USD)', fontsize=12)
plt.title('Fiscal Revenue vs Year (Fitted and Actual)', fontsize=14)
plt.legend()
plt.grid(True)
plt.tight_layout()

# 显示图形
plt.show()
