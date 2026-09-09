import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.optimize import curve_fit
plt.rcParams['font.family']='Times New Roman'

CASE_DIR = Path(__file__).resolve().parent
fd=pd.read_csv(CASE_DIR / "khorog_policy_scores.csv")
list1=[]
for i in range(5):
    list1.append(fd[f"Series_{i+1}"].values.astype(float))
#print(list1[0])
def fit_func(x,a,b,c,d):
    return a*x+b*np.sin(c*x)+d

years=np.arange(2025,2045,1)
plt.figure(figsize=(12,8))
for j in range(5):
    params,_=curve_fit(fit_func,years,list1[j])
    a,b,c,d=params
    x_smooth=np.linspace(2025,2045,1000)
    fit_rate=fit_func(x_smooth,a,b,c,d)
    plt.plot(x_smooth,fit_rate,label=f"the {j+1} policy",alpha=0.6)
    plt.scatter(years,list1[j],ls="-",linewidth=2,marker="o")
plt.xlabel("Years",fontsize=18,fontweight='bold')
plt.ylabel("the total rating",fontsize=18,fontweight='bold')
#plt.title("the total trends for Taijikstan in five different policies",fontsize=18,fontweight='bold',pad=20)
plt.xticks(np.linspace(2025,2045,5),fontsize=16,fontweight="bold")
plt.yticks(np.linspace(0.3,0.7,5),fontsize=16,fontweight="bold")
plt.legend(frameon=False,prop={'weight': 'bold'})
plt.savefig(CASE_DIR / "policy_trends.png",dpi=450,bbox_inches="tight")
plt.show()
