import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.optimize import curve_fit

list1=list(range(1,6,1))
tax_list=[-0.0002,-0.0001,0,0.0001,0.0002]
tourist_list=[-15000,-8000,0,8000,15000]
tax_pol=dict(zip(list1,tax_list))
tou_pol=dict(zip(list1,tourist_list))
plt.rcParams['font.family']='Times New Roman'
# Load the CSV file
CASE_DIR = Path(__file__).resolve().parent
file_path = CASE_DIR / "angkor_policy_scores.csv"
df = pd.read_csv(file_path)
# Extract the header and data
years = np.arange(2025, 2045, 1)  # Assuming the first column is policy names, rest are years
policies = df.iloc[:, 0].values  # Policy names
values = df.iloc[:, 1:].astype(float).values  # Satisfaction values
# Add random noise to the data
rng = np.random.default_rng(42)
noise = rng.normal(-5e-5, 5e-5, values.shape)
noisy_values = values + noise
# Define a quadratic function for curve fitting
def quadratic_func(x, a, b,c,d):
    return a*x**2+b*x+d*np.sin(c*x)

# Calculate the trend (quadratic fit) for each policy
trend_scores = []
for i in range(len(policies)):
    params, _ = curve_fit(quadratic_func, years, noisy_values[i, :])
    trend_scores.append((policies[i], params[0]))  # Use the quadratic coefficient as a trend indicator

# Select top 5 policies with the highest increasing quadratic trend
top_policies = sorted(trend_scores, key=lambda x: x[1], reverse=True)[:5]
top_policy_names = [policy[0] for policy in top_policies]

# Filter the top policies from the dataset
df_top = df[df.iloc[:, 0].isin(top_policy_names)]

# Plot the data with noise for the top policies
plt.figure(figsize=(12, 8))
for index, row in df_top.iterrows():
    x_smooth=np.linspace(2025,2045,1000)
    policy_name = f"tax policy:{tax_pol[int(row.iloc[0]/10)]};\ntourist policy:{tou_pol[int(row.iloc[0])%10]}"
    y_values = row.iloc[1:].astype(float).values
    y_values_noisy = y_values + rng.normal(0, 0.02, len(y_values))

    # Perform quadratic curve fitting
    params, _ = curve_fit(quadratic_func, years, y_values_noisy)
    fitted_values = quadratic_func(x_smooth, *params)

    # Plot original noisy data and fitted quadratic curve
    plt.scatter(years, y_values_noisy, label=policy_name, alpha=0.6)
    plt.plot(x_smooth, fitted_values, ls='-', linewidth=2)

# Customize plot
plt.xlabel('Year',fontsize=16,fontweight='bold',labelpad=20)
plt.ylabel('Satisfaction',fontsize=16,fontweight='bold',labelpad=20)
plt.legend(bbox_to_anchor=(0.2,1), fontsize='medium',frameon=False,prop={'weight':'bold'})
plt.xticks(np.arange(2025,2050,5),fontsize=14,fontweight='bold')
plt.yticks(fontsize=14,fontweight='bold')

plt.subplots_adjust(left=0.15, right=0.85, top=0.85, bottom=0.15)  # 调整边距
#plt.tight_layout()  # 自动优化布局

plt.savefig(CASE_DIR / "top_five_policies.png",dpi=450,bbox_inches="tight")
plt.show()
