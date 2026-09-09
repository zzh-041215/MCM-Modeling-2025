import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from scipy.stats import t
import seaborn as sns
from scipy.optimize import curve_fit

# 假设数据已经读取
CASE_DIR = Path(__file__).resolve().parent
file1 = CASE_DIR / "juneau_historical.csv"
d1 = pd.read_csv(file1)

Nv = d1["Visitor Numbers (People)"].values
Tv = d1["Tax Rate (%)"].values / 100
C_inf = d1["Infrastructure Investment (USD)"].values
C_env = d1["Infrastructure Investment (USD)"].values
R = d1["Annual Revenue"].values
G=d1["Glacier Melting (Cubic Km)"].values*1e9
years=np.arange(2025,2045,1)

#公式2
Co2=d1["Environmental Investment (USD)"].values
#print(Co2)

def evaluation(x,A,B,gamma1):
    C_env,Nv=x
    return A*(C_env/Nv)**gamma1+B

A2=5e8
B2=1e8
gamma2=-0.25
x_data=np.vstack((C_env,Nv))
params,_=curve_fit(f=evaluation,xdata=x_data,ydata=G,p0=(A2,B2,gamma2),bounds=([5e8,0,-1],[1e9,np.inf,-0.25]))
print(params)
a,b,c=params
G_fit=evaluation(x_data,a,b,c)
# 绘制自变量与因变量的折线图
plt.figure(figsize=(10, 6))

# 绘制 C_env 与 G 之间的关系
plt.plot(years, G_fit, label='Fitted CO2 Evaluation', color='red', linewidth=2)
plt.scatter(years, G, color='blue', label='Data Points')
# 设置标题与标签
plt.title('Glacier melting Evaluation:', fontsize=14)
plt.xlabel('years', fontsize=12)
plt.ylabel('Estimated G', fontsize=12)
plt.yticks(range(0,5000000000,1000000000))
#plt.yticks(np.arange(1e8,6e8,1e8))
plt.grid(True)
#plt.show()
plt.savefig(CASE_DIR / "glacier_melt_fit.png")
print("savings success")
