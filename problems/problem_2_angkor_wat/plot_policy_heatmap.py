import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.colors import LinearSegmentedColormap
plt.rcParams['font.family']='Times New Roman'
CASE_DIR = Path(__file__).resolve().parent
f=pd.read_csv(CASE_DIR / "angkor_policy_scores.csv")
index_number=f["Policy Number"].values
final_rating=f["Year 20"].values
plt.rcParams['font.family']='Times New Roman'
A=np.zeros((5,5))
for Tax_idx in range(5):
    for k in range(5):
        A[Tax_idx,k]=final_rating[5*Tax_idx+k]
#print(A)

# 定义行列编号
indices = [-2, -1, 0, 1, 2]

# 绘制热力图
plt.figure(figsize=(12, 8))

start_color = (109/256,110/256,246/256)  
end_color = (210/256,248/256,220/256)    

# 生成线性渐变的 colormap
colors = [start_color, end_color]
c_map = LinearSegmentedColormap.from_list("custom_cmap", colors, N=256)

plt.imshow(A, cmap=c_map, interpolation='nearest')

colorbar=plt.colorbar(label="Value")  # 添加颜色条
# 设置颜色条的标签并加粗
colorbar.set_label('Value', fontsize=14, fontweight='bold')
colorbar.ax.tick_params(labelsize=12)  # 调整颜色条刻度字体大小

# 添加刻度和标签
plt.xticks(ticks=np.arange(len(indices)), labels=indices)
plt.yticks(ticks=np.arange(len(indices)), labels=indices)
plt.xlabel("Tourist policy",fontsize=16,fontweight='bold',labelpad=20)
plt.ylabel("Tax policy",fontsize=16,fontweight='bold',labelpad=20)
#plt.title("Satisfaction heatmap with policy changes",fontsize=18,fontweight='bold',pad=20)
plt.xticks(fontsize=14,fontweight='bold')
plt.yticks(fontsize=14,fontweight='bold')
plt.subplots_adjust(left=0.15,right=0.85,top=0.85,bottom=0.15)

#plt.show()
plt.savefig(CASE_DIR / "policy_heatmap.png",dpi=450)
