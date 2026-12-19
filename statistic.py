import pandas as pd
import numpy as np
import factors
import matplotlib.pyplot as plt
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

def plot(a,b,dfs,factor_name,future):
    epoch=[]
    mean=[]
    std=[]
    t=[]
    pos=[]
    for i in range(a,b):
    
     rank=rankic(factor_name(dfs,i),future)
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
for symbol in symbols:
    df=pd.read_csv(f'data/{symbol}.csv')
    
    df['date']=pd.to_datetime(df['date'])
    df=df.sort_values('date')
    dfs.append(df)
dfs=pd.concat(dfs,axis=0,ignore_index=True)
future=factors.future(dfs)
plot(1,50,dfs,factors.turnover,future)
plot(10,50,dfs,factors.pv,future)
plot(1,50,dfs,factors.overnight,future)
plot(2,50,dfs,factors.er,future)
plot(1,50,dfs,factors.moment,future)
plot(20,50,dfs,factors.volatility,future)
plot(10,50,dfs,factors.volume,future)
plot(1,50,dfs,factors.volumemoment,future)
plot(1,50,dfs,factors.amihud,future)
plot(1,50,dfs,factors.closeloc,future)
