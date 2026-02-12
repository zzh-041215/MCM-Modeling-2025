from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import matplotlib.cm as cm
import matplotlib.colors as mcolors
from matplotlib.colors import LinearSegmentedColormap
from matplotlib import font_manager
# 读取文件
plt.rcParams['font.family']='Times New Roman'
file_name = "E:/test/plots and figures/reformatted_policy_simulation_results.csv"
fd = pd.read_csv(file_name)

# 提取数据
tax_in = fd.iloc[13].values[1:].astype(float)
tax_de = fd.iloc[67].values[1:].astype(float)
infra_in = fd.iloc[37].values[1:].astype(float)
infra_de = fd.iloc[43].values[1:].astype(float)
env_in = fd.loc[39].values[1:].astype(float)
env_de = fd.loc[41].values[1:].astype(float)
vis_in = fd.loc[37].values[1:].astype(float)
vis_de = fd.loc[49].values[1:].astype(float)

control=fd.loc[40].values[1]#设置对照组
#print(control)

years = np.arange(2025, 2045, 1)  # Y轴：年份

# 创建3D图表
fig = plt.figure(figsize=(10,6))
ax = fig.add_subplot(111, projection='3d')

# 定义 x 轴的 8 个类别
x_labels = ['Tax_de','Infra_de','Env_de','Vis_de']
x_positions = np.arange(len(x_labels))  # 8个类别的x坐标：0到7

# 准备数据
x = np.repeat(x_positions, len(years))  # 重复8个类别
y = np.tile(years, len(x_labels))  # 将年份重复，匹配8个类别
z = np.zeros_like(x)  # 初始z值为0

# 合并数据作为高度
dz = np.hstack([tax_de,infra_de, env_de,vis_de])

# 设置柱子宽度
dx = dy = 0.2  # 柱宽度

norm = mcolors.Normalize(vmin=np.min(dz), vmax=np.max(dz))  # 归一化 dz 数据
start_color = (215/256,244/256,234/256)  
end_color = (84/256,211/256,142/256)    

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

# 添加对照平面 (z=0.4848)
z_plane = 0.4848
x_plane = np.arange(len(x_labels))
y_plane = np.linspace(years[0], years[-1], len(years))

# 创建网格
X, Y = np.meshgrid(x_plane, y_plane)
Z = np.full_like(X, z_plane)

# 使用 plot_surface 添加平面
ax.plot_surface(X, Y, Z, alpha=0.5, color='gray')  # 半透明灰色平面
# 添加轴标签和标题
ax.set_xlabel("Category", fontdict={'fontsize': 14, 'fontweight': 'bold'},labelpad=20)
ax.set_ylabel("Years",fontdict={'fontsize': 14, 'fontweight': 'bold'},labelpad=20)
ax.set_zlabel("Values",fontdict={'fontsize': 14, 'fontweight': 'bold'},labelpad=20)
#ax.set_title("Ratings with policy decrease over 20 years")

# 显示图表
#plt.show()
plt.savefig("E:/test/plots and figures/1/sensitivity with single policy decrease.png",dpi=450)
