import numpy as np

A=np.array([[1,2,3,5],[1/2,1,2,3],[1/3,1/2,1,2],[1/5,1/3,1/2,1]])#朱诺市
eigenvalue,_=np.linalg.eig(A)
lambda1=np.max(np.abs(eigenvalue))
CIA=(lambda1-len(A))/(len(A)-1)
print(f"the coexistence of A is:{CIA:.3f}")
def return_weight_vector(A:np.array):
    for i in range(len(A)):
        A[:,i]/=A[:,i].sum()
    w=np.zeros(4)
    for i in range(len(A)):
        w[i]=A[i].sum()/4
    print(f"the standardized weight vector is:{w}")

return_weight_vector(A)
B=np.array([[1,1.5,7,3],[2/3,1,5,2],[1/7,1/5,1,1/3],[1/3,1/2,3,1]])
eigenvalue,_=np.linalg.eig(B)
lambda2=max(np.abs(eigenvalue))
CIB=(lambda2-len(B))/(len(B)-1)
print(f"the coexistence of B is:{CIB:.3f}")
return_weight_vector(B)
def total_ranking(x:np.array,w:np.array)->float:
    n=len(x)
    sum=0
    for i in range(n):
        sum+=w[i]*x[i]
    return sum
