import pandas as pd
import numpy as np
from scipy.optimize import dual_annealing


# 假设初始的税率、游客数量、基础设施和环保投入
initial_Tv = 0.046 # 初始税率5%
initial_Nv = 152900# 游客数量
initial_C_infra = 17800000 # 基础设施投入
initial_C_env = 17000000 # 环保投入

# 每个参数的年增减值
tax_rate_change = 0.01 # 税率增减 1%
visitor_change = 10000 # 游客数量增减 10000
infra_change = 200000 # 基础设施增减 200000
env_change = 200000 # 环保投入增减 200000

# 定义政策选项的变动范围
policy_options = ['increase', 'constant', 'decrease'] # 增加、不变、减少

# 模拟未来 20 年的结果
years = 20
results = []

# 遍历所有 81 种政策组合
for tax_policy in policy_options:
    for visitor_policy in policy_options:
        for infra_policy in policy_options:
            for env_policy in policy_options:
# 初始化每个政策组合的变量
                Tv = initial_Tv
                Nv = initial_Nv
                C_infra = initial_C_infra
                C_env = initial_C_env
                yearly_results = []
# 模拟每年变化
                for year in range(years):
                    if tax_policy == 'increase':
                        Tv += tax_rate_change
                    elif tax_policy == 'decrease':
                        Tv -= tax_rate_change
                    if visitor_policy == 'increase':
                        Nv += visitor_change
                    elif visitor_policy == 'decrease':
                        Nv -= visitor_change
                    if infra_policy == 'increase':
                        C_infra += infra_change
                    elif infra_policy == 'decrease':
                        C_infra -= infra_change
                    if env_policy == 'increase':
                        C_env += env_change
                    elif env_policy == 'decrease':
                        C_env -= env_change

                S1 = 250 * (1 + Tv) * Nv * np.exp(-0.01 * Tv**2) - C_infra - C_env
                S2 = 250000 * (C_env / Nv)**(-1/3) + 30000
                S3 = 1000000000 * (C_env / Nv)**(-1/4) + 200000000
                S4 = C_infra / Nv

                yearly_results.append((year + 1, Tv, Nv, C_infra, C_env, S1, S2, S3, S4))

                results.append((tax_policy, visitor_policy, infra_policy, env_policy, yearly_results))

                # 定义目标函数
def objective_function(policy_combination):
    tax_policy, visitor_policy, infra_policy, env_policy = policy_combination
    Tv = initial_Tv
    Nv = initial_Nv
    C_infra = initial_C_infra
    C_env = initial_C_env
    for year in range(years):
        if tax_policy == 'increase':
            Tv += tax_rate_change
        elif tax_policy == 'decrease':
            Tv -= tax_rate_change
        if visitor_policy == 'increase':
            Nv += visitor_change
        elif visitor_policy == 'decrease':
            Nv -= visitor_change
        if infra_policy == 'increase':
            C_infra += infra_change
        elif infra_policy == 'decrease':
            C_infra -= infra_change
        if env_policy == 'increase':
            C_env += env_change
        elif env_policy == 'decrease':
            C_env -= env_change
    S1 = 250 * (1 + Tv) * Nv * np.exp(-0.01 * Tv**2) - C_infra - C_env
    S2 = 250000 * (C_env / Nv)**(-1/3) + 30000
    S3 = 1000000000 * (C_env / Nv)**(-1/4) + 200000000
    S4 = C_infra / Nv
    return -(S1 + S2 + S3 + S4)  # Minimize the negative of the sum of S1, S2, S3, and S4
bounds = [(0, 2), (0, 2), (0, 2), (0, 2)]  # Policy options are encoded as 0, 1, 2
def decode_policy(policy_code):
    return [policy_options[int(code)] for code in policy_code]
result = dual_annealing
lambda x: objective_function(decode_policy(x)),
bounds=bounds,
maxiter=1000
optimal_policy = decode_policy(result.x)
print("Optimal Policy Combination:")
print("Tax Policy:", optimal_policy[0])
print("Visitor Policy:", optimal_policy[1])
print("Infrastructure Policy:", optimal_policy[2])
print("Environmental Policy:", optimal_policy[3])
print("Objective Function Value:", -result.fun)