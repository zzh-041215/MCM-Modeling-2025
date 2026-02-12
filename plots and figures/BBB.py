import numpy as np
import pandas as pd

# 假设初始的税率、游客数量、基础设施和环保投入
initial_Tv = 0.046  # 5%
initial_Nv = 1529000  # 游客数量
initial_C_infra = 17800000  # 基础设施投入
initial_C_env = 17000000  # 环保投入

# 每个参数的年增减值
tax_rate_change = [-2e-4,-1e-4,0,1e-4,2e-4]  # 税率增减 1%
visitor_change = [-15000,8000,0,8000,15000]  # 游客数量增减 10000
infra_change = 200000  # 基础设施增减 200000
env_change = 200000  # 环保投入增减 200000

# 定义政策选项的变动范围
policy_options = [1,2,3,4,5]  # 增加、不变、减少

# 模拟未来 20 年的结果
years = 20
results = []

for tax_policy in policy_options:
    for visitor_policy in policy_options:
        for infra_policy in policy_options:
            for env_policy in policy_options:
                Tv = initial_Tv
                Nv = initial_Nv
                C_infra = initial_C_infra
                C_env = initial_C_env
                policy_result = []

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

                    # 计算 S1-S5
                    S1 = 250 * (1 + Tv) * Nv * np.exp(-0.01 * Tv**2) - C_infra - C_env
                    S2 = 250000 * (C_env / Nv)**(-1/3) + 30000
                    S3 = 1000000000 * (C_env / Nv)**(-1/4) + 200000000
                    S4 = C_infra / Nv
                    S5 = 1 / (1 + np.exp(-(1 - (0.5* Nv) / (5.5 + 1 * C_infra) - 37 * Tv)))

                    policy_result.append((year + 1, Tv, Nv, C_infra, C_env, S1, S2, S3, S4, S5))

                results.append((tax_policy, visitor_policy, infra_policy, env_policy, policy_result))

# 将结果输出为 CSV 文件
output_data = []
for policy_combination in results:
    tax_policy, visitor_policy, infra_policy, env_policy, policy_result = policy_combination
    for values in policy_result:
        year, Tv, Nv, C_infra, C_env, S1, S2, S3, S4, S5 = values
        output_data.append([tax_policy, visitor_policy, infra_policy, env_policy, year, Tv, Nv, C_infra, C_env, S1, S2, S3, S4, S5])

columns = ['Tax Policy', 'Visitor Policy', 'Infrastructure Policy', 'Environmental Policy', 'Year', 'Tax Rate', 'Visitors', 'Infrastructure', 'Environmental', 'S1', 'S2', 'S3', 'S4', 'S5']
output_df = pd.DataFrame(output_data, columns=columns)

output_df.to_csv('D:/RA/policy_simulation_results.csv', index=False)