import numpy as np
import pandas as pd
from pathlib import Path

CASE_DIR = Path(__file__).resolve().parent

initial_Tv = 0.028
initial_Nv = 1.2e6  # 游客数量
initial_C_infra = 6.72e6  # 基础设施投入
initial_C_env = 6.03e6  # 环保投入

# 每个参数的年增减值
tax_rate_change = [-2e-4,-1e-4,0,1e-4,2e-4]  # 税率增减 1%
visitor_change = [-15000,8000,0,8000,15000] 
#infra_change = 200000  # 基础设施增减 200000
#env_change = 200000  # 环保投入增减 200000

# 定义政策选项的变动范围
policy_options = [1,2,3,4,5]  # 增加、不变、减少
tax_pol=dict(zip(policy_options,tax_rate_change))
vis_pol=dict(zip(policy_options,visitor_change))
# 模拟未来 20 年的结果


years = 20
results = []

for i,tax_policy in enumerate(tax_pol):
    for j,vis_policy in enumerate(vis_pol):
        Tv=initial_Tv
        Nv=initial_Nv
        C_env=initial_C_env
        C_infra=initial_C_infra
        policy_result=[]
        for year in range(years):
            Tv+=tax_pol[tax_policy]
            Nv+=vis_pol[vis_policy]
            S1=60 * (1 + Tv) * Nv * np.exp(-0.01 * Tv**2) - C_infra - C_env
            S2=170000*(C_env/Nv)**(-0.5)+50000
            S3 = 1 / (1 + np.exp(-(1 - (0.5* Nv) / (5.5 + 1 * C_infra) - 37 * Tv)))
            S4=C_infra / Nv
            results.append([i+1, j+1, year+2025, S1, S2, S3, S4])

columns = ['Tax Policy Index', 'Visitor Policy Index', 'Year', 'S1', 'S2', 'S3', 'S4']
output_df = pd.DataFrame(results, columns=columns)

# 将结果保存为 CSV 文件
output_df.to_csv(CASE_DIR / "angkor_policy_simulation.csv", index=False)

print("Simulation results saved to CSV!")
