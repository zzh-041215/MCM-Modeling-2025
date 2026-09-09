import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

file_num="E:/test/total_satisfaction_in_society.xlsx"
data=pd.read_excel(file_num)
Vm=2*10**6#设定最大的游客数量
R_max=5*10**8#设定最大的财政收入
Tm=0.05
inf_max=2e5
Nv=data["Visitor Numbers (People)"].values/Vm
Tv=data["Tax Rate (%)"].values/(100*Tm)
f3=data["positive index"].values
USD=data["Infrastructure Investment (USD)"].values/inf_max