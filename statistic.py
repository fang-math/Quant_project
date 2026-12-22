import pandas as pd
import numpy as np
import factors
import matplotlib.pyplot as plt
import seaborn as sns
#此处处理数据，得到rankic随因子参数的变化规律
def rankic(factor,future):
    df=pd.merge(factor,future,on=['date','stock'],how='inner')
    rankic=df.groupby('date').apply(lambda x: x[factor.columns[-1]].corr(x[future.columns[-1]],method='spearman'))
    return rankic
epoch=[]
mean=[]
std=[]
t=[]
pos=[]
#得到因子的平均协方差，输入因子dataframe组成的列表
def factor_corr(factorgroup):
   names=[i.columns[-1] for i in factorgroup]
   m=pd.DataFrame(0.0,index=names,columns=names)
   n=len(names)
   for i in range(n):
      m.iloc[i,i]=1
      for j in range(i+1,n):
         df=pd.merge(factorgroup[i],factorgroup[j],on=['date','stock'],how='inner')
         ans=df.groupby('date').apply(lambda x:x[factorgroup[i].columns[-1]].corr(x[factorgroup[j].columns[-1]],method='spearman'))
         m.iloc[i,j]=ans.abs().mean()
         m.iloc[j,i]=m.iloc[i,j]
   return m
#将因子标准化
def stand(factor):
   df=factor.copy()
   df[df.columns[-1]]=df.groupby('date')[df.columns[-1]].transform(lambda x:(x-x.mean())/x.std())
   return df
#将标准化后的因子组合,输入因子列表
def combine(factorgroups):
   df=stand(factorgroups[0])
   for i in range(1,len(factorgroups)):
      df.iloc[:,-1]=df.iloc[:,-1]*i/(i+1)+stand(factorgroups[i]).iloc[:,-1]/(i+1)
   df=df.rename(columns={df.columns[-1]:'average factor'})
   return df
def plot(a,b,dfs,factor_name,future):
    epoch=[]
    mean=[]
    std=[]
    t=[]
    pos=[]
    for i in range(a,b):
     factor=factor_name(dfs,i)
     rank=rankic(factor,future)
     rank=rank.dropna()
     mean.append(rank.mean())
     std.append(rank.std())
     t.append(mean[-1]/std[-1]*np.sqrt(rank.count())*0.1*0.1)
     pos.append((rank>0).mean()-0.5)
     epoch.append(i)
    plt.figure()
    plt.plot(epoch,mean,color='blue',label='mean')
    plt.title(factor_name.__name__)
    plt.plot(epoch,t,color='green',label='t*0.01')
    plt.plot(epoch,pos,color='yellow',label='pos-0.5')
    plt.axhline(y=0,color='red',linestyle='--')
    plt.legend()

    plt.show()


symbols = [    "sh600519", "sz000858", "sh600036", "sh601398",    "sz000001", "sh601318", "sh600030", "sz300750",    "sh688981", "sz002594", "sz300059", "sh600276",    "sz300760", "sh600900", "sh601012", "sh600031",    "sh601100", "sh600309", "sh600887", "sh600104",    "sz000333", "sz000651", "sh601888", "sh600809",    "sz002415", "sh601899", "sh600028", "sh601088",    "sh600050", "sh688111"]
dfs=[]
if __name__=='__main__':
 for symbol in symbols:
    df=pd.read_csv(f'data/{symbol}.csv')
    
    df['date']=pd.to_datetime(df['date'])
    df=df.sort_values('date')
    dfs.append(df)
 dfs=pd.concat(dfs,axis=0,ignore_index=True)
 future=factors.future(dfs)
 #plot(1,50,dfs,factors.turnover,future)
 #plot(10,50,dfs,factors.pv,future)
 #plot(1,50,dfs,factors.overnight,future)
 #plot(2,50,dfs,factors.er,future)
 #plot(1,50,dfs,factors.moment,future)
 #plot(10,50,dfs,factors.volume,future)
 #plot(1,50,dfs,factors.volumemoment,future)
 #plot(1,50,dfs,factors.amihud,future)
 #plot(1,50,dfs,factors.closeloc,future)
 factorgroup=[factors.moment(dfs,1),factors.volatility(dfs,30),factors.volumemoment(dfs,4),factors.turnover(dfs,5),factors.pv(dfs,30),factors.er(dfs,10)]
 #m=factor_corr(factorgroup)
 #plt.figure()
 #sns.heatmap(m,annot=True,fmt='.3f',cmap='Blues')
 #plt.title('Mean Absolute Rank Correlation')
 #plt.show()
 #factor5=factorgroup[:2]+factorgroup[3:]
 #average=combine(factor5)
 #ic=rankic(average,future).dropna()

 #print('Mean IC:',ic.mean())
 #print('IC Std:',ic.std())
 #print('ICIR:',ic.mean()/ic.std())
 #print('t:',ic.mean()/ic.std()*np.sqrt(len(ic)))
 #print('Negative Rate:',(ic<0).mean())
 #构造ic矩阵
 

    
