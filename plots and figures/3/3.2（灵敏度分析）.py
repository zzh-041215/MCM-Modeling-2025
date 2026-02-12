from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import matplotlib.cm as cm
import matplotlib.colors as mcolors
from matplotlib.colors import LinearSegmentedColormap
# 读取文件
file_name = "E:/test/plots and figures/3/policy_20_years_data_adjusted.csv"
fd = pd.read_csv(file_name)

# 提取数据
plt.rcParams['font.family']='Times New Roman'
P_ch=fd["Change_P"].values.astype(float)
Tv_ch=fd["Change_Tv"].values.astype(float)
Nv_ch=fd["Change_Nv"].values.astype(float)
Env_ch=fd["Change_Cenv"].values.astype(float)

years = np.arange(2025, 2045, 1)  # Y轴：年份

# 创建3D图表
fig = plt.figure(figsize=(10,6))
ax = fig.add_subplot(111, projection='3d')

# 定义 x 轴的 4 个类别
x_labels = ['Tax_in','Infra_in','Env_in','Vis_in']
x_positions = np.arange(len(x_labels))  # 8个类别的x坐标：0到7

# 准备数据
x = np.repeat(x_positions, len(years))  # 重复8个类别
y = np.tile(years, len(x_labels))  # 将年份重复，匹配8个类别
z = np.zeros_like(x)  # 初始z值为0

# 合并数据作为高度
dz = np.hstack([P_ch,Tv_ch,Nv_ch,Env_ch])

# 设置柱子宽度
dx = dy = 0.2  # 柱宽度

norm = mcolors.Normalize(vmin=np.min(dz), vmax=np.max(dz))  # 归一化 dz 数据
start_color = (106/256,149/256,241/256)  
end_color = (222/256,229/256,247/256)    

# 生成线性渐变的 colormap
colors = [start_color, end_color]
c_map = LinearSegmentedColormap.from_list("custom_cmap", colors, N=256)


# 为每个柱子设置颜色
colors = c_map(norm(dz))  # 根据 dz 值获取对应颜色
# 绘制3D柱状图
ax.bar3d(x, y, z, dx, dy, dz, shade=True,color=colors)

# 设置x轴的标签
ax.set_xticks(x_positions)
ax.set_xticklabels(x_labels)

ax.set_xlabel("Category", fontdict={'fontsize': 14, 'fontweight': 'bold'},labelpad=20)
ax.set_ylabel("Years", fontdict={'fontsize': 14, 'fontweight': 'bold'},labelpad=20)
ax.set_zlabel("Values", fontdict={'fontsize': 14, 'fontweight': 'bold'},labelpad=20)

#plt.show()
plt.savefig("E:/test/plots and figures/3/sensitivity with single policy change.png",dpi=450)
print("figure saving success!")
