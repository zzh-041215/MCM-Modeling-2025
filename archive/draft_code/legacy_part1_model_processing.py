import pandas as pd
import numpy as np
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

# 读取数据
data = pd.read_excel(r'E:\test\taxes1.xlsx')

# 提取变量
# 提取基础变量
T_v = data['T_v']  # 税收水平
C_env = data['C_env']  # 环保投入
N_v = data['N_v']  # 游客数量
C_infra = data['C_infra']  # 基础设施投资

def calculate_R_base(N_v, T_v, C_infra, alpha1, alpha2, alpha3, alpha4):
    return alpha1 * N_v + alpha2 * T_v + alpha3 * N_v * T_v - alpha4 * C_infra

def calculate_Capacity_env_base(N_v, C_env, beta1, beta2, beta3):
    return beta1 - beta2 * N_v + beta3 * C_env

def calculate_Capacity_social_base(N_v, T_v, C_infra, gamma1, gamma2, gamma3, gamma4):
    return gamma1 + gamma2 * N_v - gamma3 * T_v + gamma4 * C_infra

def calculate_Capacity_infra_base(N_v, C_infra, delta1, delta2, delta3):
    return delta1 + delta2 * C_infra - delta3 * N_v

# 初始参数（可调整）
alpha_params = [1.0, 1.0, 1.0, 1.0]
beta_params = [1.0, 1.0, 1.0]
gamma_params = [1.0, 1.0, 1.0, 1.0]
delta_params = [1.0, 1.0, 1.0]

# 计算中间变量
R_base = calculate_R_base(N_v, T_v, C_infra, *alpha_params)
Capacity_env_base = calculate_Capacity_env_base(N_v, C_env, *beta_params)
Capacity_social_base = calculate_Capacity_social_base(N_v, T_v, C_infra, *gamma_params)
Capacity_infra_base = calculate_Capacity_infra_base(N_v, C_infra, *delta_params)

# 将计算结果添加到数据表中
data['R_base'] = R_base
data['Capacity_env_base'] = Capacity_env_base
data['Capacity_social_base'] = Capacity_social_base
data['Capacity_infra_base'] = Capacity_infra_base

# 显示计算结果
print(data[['R_base', 'Capacity_env_base', 'Capacity_social_base', 'Capacity_infra_base']].head())

# 定义拟合函数（以 R_base 为例）
def fit_R_base(x, alpha1, alpha2, alpha3, alpha4):
    N_v, T_v, C_infra = x
    return alpha1 * N_v + alpha2 * T_v + alpha3 * N_v * T_v - alpha4 * C_infra

# 拟合 R_base 的参数
x_data = (N_v, T_v, C_infra)
y_data = data['R_base']

popt, pcov = curve_fit(fit_R_base, x_data, y_data, p0=alpha_params)
print("Fitted parameters for R_base:", popt)

    # 假设未来 20 年的基础变量趋势
years = np.arange(2025, 2045)
future_T_v = np.linspace(T_v.iloc[-1], T_v.iloc[-1] * 1.2, len(years))
future_C_env = np.linspace(C_env.iloc[-1], C_env.iloc[-1] * 1.5, len(years))
future_N_v = np.linspace(N_v.iloc[-1], N_v.iloc[-1] * 1.3, len(years))
future_C_infra = np.linspace(C_infra.iloc[-1], C_infra.iloc[-1] * 1.4, len(years))

    # 计算未来 20 年的中间变量
future_R_base = calculate_R_base(future_N_v, future_T_v, future_C_infra, *popt)
future_Capacity_env_base = calculate_Capacity_env_base(future_N_v, future_C_env, *beta_params)
future_Capacity_social_base = calculate_Capacity_social_base(future_N_v, future_T_v, future_C_infra, *gamma_params)
future_Capacity_infra_base = calculate_Capacity_infra_base(future_N_v, future_C_infra, *delta_params)
plt.figure()
plt.plot(years, future_R_base, label='R_base (Economic Revenue)')
plt.plot(years, future_Capacity_env_base, label='Capacity_env_base (Environmental Capacity)')
plt.plot(years, future_Capacity_social_base, label='Capacity_social_base (Social Satisfaction)')
plt.plot(years, future_Capacity_infra_base, label='Capacity_infra_base (Infrastructure Capacity)')
plt.xlabel('Year')
plt.ylabel('Value')
plt.title('Future Trends (2025-2045)')
plt.legend()
plt.show()
