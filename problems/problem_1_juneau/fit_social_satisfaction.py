import numpy as np
from pathlib import Path
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import pearsonr,t
from scipy import stats
from matplotlib.colors import LinearSegmentedColormap

plt.rcParams['font.family']='Times New Roman'

CASE_DIR = Path(__file__).resolve().parent
file_num = CASE_DIR / "juneau_historical.csv"
data=pd.read_csv(file_num)
Vm=2*10**6#设定最大的游客数量
R_max=5*10**8#设定最大的财政收入
Tm=0.05
inf_max=2e5
Nv=data["Visitor Numbers (People)"].values#/vm
#print(Nv)
#R=data["Annual Revenue "].values/R_max
Tv=data["Tax Rate (%)"].values#/100#*Tm)
f3=data["positive index"].values
USD=data["Infrastructure Investment (USD)"].values*100#/inf_max
m=np.max(f3)
M=np.min(f3)
print(f"the original max:{m},min:{M}")
#print(USD)
#print(f"f3{f3}")

def model(x,a,b,c,d):
    Nv=x[:,0]
    Tv=x[:,1]
    USD=x[:,2]
    return 1/(1+np.exp(-1+a*Nv/(b+c*USD)+d*Tv))

def model1(x,a,b,c,d):
    Nv=x[:,0]
    Tv=x[:,1]
    USD=x[:,2]
    return -1+a*Nv/(b+c*USD)+d*Tv

x_data=np.vstack((Nv,Tv,USD)).T

params,covariance=curve_fit(model,x_data,f3,bounds=([0.5,0,-0.5,0],[np.inf,np.inf,1,np.inf]))

a,b,c,d=params
print(f"拟合的a: {a:.4f}, 拟合的b: {b:.4f}, 拟合的c: {c:.4f},拟合的d:{d:.4f}")

# 获取参数的标准误差
perr = np.sqrt(np.diag(covariance))

# 计算预测值的雅可比矩阵
y_pred = model(x_data, a, b, c, d)
J = np.zeros((len(f3), len(params)))  # 雅可比矩阵 (len(f3) x len(params))
delta = 1e-6  # 微小扰动，用于近似计算偏导数
for i, param in enumerate(params):
    param_values = params.copy()
    param_values[i] += delta
    J[:, i] = (model(x_data, *param_values) - y_pred) / delta

# 计算预测值的方差
pred_var = np.sum(J @ covariance * J, axis=1)

# 计算置信区间
dof = len(f3) - len(params)
alpha = 0.05  # 置信水平
t_val = t.ppf(1 - alpha / 2, dof)  # t 分布的临界值
ci_lower = y_pred - t_val * np.sqrt(pred_var)
ci_upper = y_pred + t_val * np.sqrt(pred_var)
#for i, (lower, upper) in enumerate(zip(ci_lower, ci_upper)):
    #print(f"预测值 {y_pred[i]:.4f} 的置信区间为 [{lower:.4f}, {upper:.4f}]")

years = np.arange(2005, 2025)  # 横坐标年份

plt.figure(figsize=(10, 6))

# 绘制原始数据点
plt.plot(years, y_pred, label="predicted", color='blue', marker='o')

plt.fill_between(years, ci_lower, ci_upper, color='blue', alpha=0.2, label="fiducial rate")

# 设置图表标题和标签
#plt.title("the predicted value and fiducial rate (2005-2024)")
plt.xlabel("years",labelpad=20,fontsize=16,fontweight='bold')
plt.ylabel("predicted social satisfaction",fontsize=16,fontweight='bold')
plt.xticks(fontsize=14,fontweight='bold')
plt.yticks(fontsize=14,fontweight='bold')
plt.legend()

#plt.grid(True)
plt.subplots_adjust(left=0.15, right=0.85, top=0.85, bottom=0.15)  # 调整边距
plt.savefig(CASE_DIR / "social_satisfaction_fit.png",dpi=450)
plt.show()

list1=model(x_data,a,b,c,d)
# 验证前二十年的数据
y_fit_actual = model(x_data, a, b, c, d)
#print(y_fit_actual)

# 打印实际值和拟合值
#for i in range(20):
    #print(f"Year {i+1}: Actual f3 = {f3[i]:.4f}, Fitted y_fit = {y_fit_actual[i]:.4f}")
#print(list1)

# 6. 计算每个参数的 p-value
perr = np.sqrt(np.diag(covariance))  # 参数标准误差
p_values = np.exp(-0.5 * (params / perr)**2)  # 简化计算 p-value 的方式

# 7. 计算皮尔逊相关系数
corr_Tv, _ = stats.pearsonr(Tv, f3)
corr_USD, _ = stats.pearsonr(USD, f3)
corr_Nv, _ = stats.pearsonr(Nv, f3)

print(f"相关性系数 Nv 和 y: {abs(corr_Nv):.4f}")
print(f"相关性系数 Tv 和 y: {abs(corr_Tv):.4f}")
print(f"相关性系数 USD 和 y: {abs(corr_USD):.4f}")

f3=sorted(f3,reverse=True)
#print(f3)
y_fit=model(x_data,a,b,c,d)
#print(y_fit)
ss_res = np.sum((f3 - y_fit)**2)  # 残差平方和
ss_tot = np.sum((f3 - np.mean(f3))**2)  # 总平方和
r2 = 1 - (ss_res / ss_tot)
print(f"R2:{r2**2:.4f}")
# 固定 USD 值
USD_fixed = 0.8  # 固定的 USD 值

if __name__ == '__main__':
    Tv_vals = np.linspace(0, 5, 10)  
    Nv_vals = np.linspace(0, 1, 10) 
    Tv_grid, Nv_grid = np.meshgrid(Tv_vals, Nv_vals)

    # 将固定
    x_data_grid = np.array([Nv_grid.ravel(), Tv_grid.ravel(), np.full_like(Tv_grid.ravel(), USD_fixed)]).T

    y_fit_grid = model(x_data_grid, a, b, c, d).reshape(Tv_grid.shape)
    #print(y_fit_grid)

    start_color = (226/256,127/256,247/256)  
    end_color = (250/256,241/256,72/256)    

    # 生成线性渐变的 colormap
    colors = [start_color, end_color]
    c_map = LinearSegmentedColormap.from_list("custom_cmap", colors, N=256)

    # 绘制热力图
    plt.figure(figsize=(10, 7))
    heatmap = plt.contourf(Tv_grid, Nv_grid, y_fit_grid, levels=200, cmap=c_map)
    cbar = plt.colorbar(heatmap)
    cbar.set_label("y_fit", fontsize=14,fontweight='bold')

    # 在每个点标注 y_fit 值
    #for i in range(len(Nv_vals)):
        #for j in range(len(Tv_vals)):
            #plt.text(Tv_grid[i, j], Nv_grid[i, j], f"{y_fit_grid[i, j]:.2f}",
                    #color="white", ha="center", va="center", fontsize=8)

    # 添加标签
    #plt.title(r"$f_3 = \frac{1}{1 + e^{-1 + \frac{" + f"{a:.2f}" + " \cdot N_v}{"
          #+ f"{b:.2f}" + " + " + f"{c:.2f}" + " \cdot USD} + "
          #+ f"{d:.2f}" + " \cdot T_v}}$", fontsize=14, color="green")
    plt.xlabel("Tax Rate (Tv)", fontsize=16,fontweight='bold',labelpad=20)
    plt.ylabel("Visitor Numbers Rate (Nv/Nmax)", fontsize=16,fontweight='bold',labelpad=20)
    plt.xticks(np.linspace(np.min(Tv_vals),np.max(Tv_vals),5),fontsize=14,fontweight='bold')
    plt.yticks(np.linspace(np.min(Nv_vals),np.max(Nv_vals),5),fontsize=14,fontweight='bold')
    
    plt.subplots_adjust(left=0.15, right=0.85, top=0.9, bottom=0.2)  # 调整边距
    #plt.tight_layout()
    #plt.grid(which='major', color='grey', linewidth=0.7, alpha=0.9)
    plt.savefig(CASE_DIR / "social_satisfaction_heatmap.png",dpi=450)
    plt.show()
    print("Saving success!")
