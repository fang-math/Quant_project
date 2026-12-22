import pandas as pd
import numpy as np
import cvxpy as cp
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif']=['Microsoft YaHei']
plt.rcParams['axes.unicode_minus']=False
nav=pd.read_csv('nav.csv',index_col='date',parse_dates=True)
returns=nav.pct_change()
returns.iloc[0,:]=nav.iloc[0,:]-1
#得到逐日收益矩阵
window=20
keep=5
risk=20
w_init=np.array([0,0,1,0,0])
weight=[w_init]

ret=returns.values
#获得调仓日的未来收益估计，输入滚动窗口里的矩阵，返回未来收益率估计和协方差估计
class statis:
    def __init__(self,x,keep=15):
        self.x=x
        self.keep=keep
    #先滚动求和    
    def cumret(self):
        ans=[self.x[0:keep].mean(axis=0)]
        for i in range(1,self.x.shape[0]-keep+1):
           ans.append(ans[-1]+(self.x[i+keep-1]-self.x[i-1])/self.keep)
        ans=np.array(ans)
        return ans
    def mu(self):#求未来收益率估计
        m=self.cumret().mean(axis=0)
        return m
    def cor(self):#方差估计
        m=self.cumret()
        ans=np.cov(m,rowvar=False)
        return ans
#优化器
def optimize(mu,sigma,risk):
    w=cp.Variable((len(mu)))
    objective=cp.Maximize(mu@w-risk/2*cp.quad_form(w,sigma))
    constraints=[cp.sum(w)==1,w>=0]
    problem=cp.Problem(objective,constraints)
    problem.solve(solver=cp.OSQP)
    return w.value

for i in range(1,ret.shape[0]):
    if i<window or i%keep!=0:
        weight.append(weight[-1])
    else:
        m=statis(ret[i-window:i,:], keep)
        weight.append(optimize(m.mu(),m.cor(),risk))
weight=np.array(weight)

adret=(returns*weight).sum(axis=1).to_frame(name='optmethod')
profit=(adret+1).cumprod()-1
if __name__=='__main__':
 print(weight)
 profit.plot()
 plt.title(f'keep{keep}days,look back{window}days,the risk is{risk}')
 plt.show()




