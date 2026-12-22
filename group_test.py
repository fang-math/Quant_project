import numpy as np
import statistic
import pandas as pd
import factors
import matplotlib.pyplot as plt
import optimization as opt
#输入股票时间序列的因子，未来收益率（或者策略），得到收益率序列,以股票平均分配作为benchmark,且索引为date
def test(factor, future, n=5, negative=True):
    factor=factor.copy()
    if not negative:
       factor.iloc[:,-1]=-factor.iloc[:,-1]
    df=pd.merge(factor,future,on=['date','stock'],how='inner')
    benchmark=df.groupby('date')['future'].mean()
    returns=df.groupby('date').apply(lambda x:x.nsmallest(n,factor.columns[-1])[future.columns[-1]].mean())
    return pd.DataFrame({factor.columns[-1]:returns,'benchmark':benchmark})
#技术指标,输入行为收益率的列表
class evaluate:
    def __init__(self,returns,annualdays=242,rf=0):
      self.returns=returns.dropna()
      self.annualdays=annualdays
      self.rf=rf
      self.T=len(self.returns)
    def annual_return(self):
      return (self.returns.mean())*self.annualdays
    def win_rate(self):
       return (self.returns>0).mean()
    def annual_volatility(self):
       return self.returns.std()*np.sqrt(self.annualdays)
    def sharpe(self):
       return (self.annual_return()-self.rf)/self.annual_volatility()
    def geo_annual_return(self):
       return ((1+self.returns).prod())**(self.annualdays/self.T)-1      
symbols = [    "sh600519", "sz000858", "sh600036", "sh601398",    "sz000001", "sh601318", "sh600030", "sz300750",    "sh688981", "sz002594", "sz300059", "sh600276",    "sz300760", "sh600900", "sh601012", "sh600031",    "sh601100", "sh600309", "sh600887", "sh600104",    "sz000333", "sz000651", "sh601888", "sh600809",    "sz002415", "sh601899", "sh600028", "sh601088",    "sh600050", "sh688111"]
if __name__ == '__main__':
 dfs=[]
 for symbol in symbols:
    df=pd.read_csv(f'data/{symbol}.csv')
    df['date']=pd.to_datetime(df['date'])
    df=df.sort_values('date')
    dfs.append(df)
 dfs=pd.concat(dfs,axis=0,ignore_index=True)
 factorgroup=[factors.moment(dfs,1),factors.volatility(dfs,30),factors.volumemoment(dfs,4),factors.turnover(dfs,5),factors.pv(dfs,30),factors.er(dfs,10)]
 future=factors.future(dfs)
 df=pd.DataFrame(index=['annual_return','win_rate','annual_volatility','sharpe','geo_annual_return'])
 for i in factorgroup:
    ans=test(i,factors.future(dfs))
    res=evaluate(ans.iloc[:,0])
    df[i.columns[-1]]=[res.annual_return(),res.win_rate(),res.annual_volatility(),res.sharpe(),res.geo_annual_return()]
 ans=test(statistic.combine(factorgroup[:2]+factorgroup[3:]),future)
 res=evaluate(ans.iloc[:,0])
 df[ans.columns[0]]=[res.annual_return(),res.win_rate(),res.annual_volatility(),res.sharpe(),res.geo_annual_return()]
 res=evaluate(opt.adret.iloc[:,0])
 df[opt.adret.columns[0]]=[res.annual_return(),res.win_rate(),res.annual_volatility(),res.sharpe(),res.geo_annual_return()]
 plt.figure()
 plt.axis('off')
 table=plt.table(cellText=df.round(4).values,rowLabels=df.index,colLabels=df.columns,bbox=[0,0,1,0.5])
 plt.title('factor performance')
 table.auto_set_font_size(False)
 table.set_fontsize(5)
 plt.show()
#绘制perfoman.png的代码
#for i in factorgroup:
#   ans=test(i,factors.future(dfs))
#   ans=(1+ans).cumprod()-1
#   ans.plot()
#   plt.show()
#绘制returncurve的代码
#测试加权平均的因子：
#ans=test(statistic.combine(factorgroup[:2]+factorgroup[3:]),future)
#res=evaluate(ans.iloc[:,0])
#df=pd.DataFrame(index=['annual_return','win_rate','annual_volatility','sharpe','geo_annual_return'])
#df['average']=[res.annual_return(),res.win_rate(),res.annual_volatility(),res.sharpe(),res.geo_annual_return()]
#print(df)
#ans=(1+ans).cumprod()-1
#ans.plot()
#plt.show()
#将收益矩阵存起来以便做凸优化的代码，存储的nav，第i行表示第i日信号产生的累计净收益，初始资金设为1
 factor5=factorgroup[:2]+factorgroup[3:]
 
 #  ans=(1+ans).cumprod()
  # nav[factor.columns[-1]]=ans.iloc[:,0]
 #  nav=nav.dropna()
# nav.to_csv('nav.csv')
#内优化因子


