import pandas as pd
#这个脚本是构造各种因子以及收益率，这些函数返回值为长格式的dataframe，包含date,stock和因子值。这里输入的数据必须是先排股票顺序再排时间顺序
def moment(dfs,per):
     df=dfs[['date','stock','close']].copy()

     df[f'moment{per}']=(df.groupby('stock')['close'].pct_change(per))
     return df[['date','stock',f'moment{per}']]
      #构造动量因子
def volatility(dfs,per):
     df=dfs[['date','stock','close']].copy()
     
     df[f'volatility{per}']=df.groupby('stock')['close'].transform(lambda x:x.pct_change().rolling(per).std())
     return df[['date','stock',f'volatility{per}']]
      #构造收益率波动因子
def future(dfs):
     df=dfs[['date','stock','open']].copy()
     df['future']=df.groupby('stock')['open'].shift(-2)/df.groupby('stock')['open'].shift(-1)-1
     return df[['date','stock','future']]
      #构造未来收益率

def volume(dfs,per):
     df=dfs[['date','stock','volume']].copy()
     df[f'volume{per}']=df.groupby('stock').apply(lambda x:x['volume']/x['volume'].rolling(per).mean()).values
     return df[['date','stock',f'volume{per}']]
      #构造成交量异常因子
def volumemoment(dfs,per):
        df=dfs[['date','stock','volume']].copy()
        df[f'volumemoment{per}']=df.groupby('stock')['volume'].transform(lambda x:x.rolling(per).mean()/x.rolling(2*per).mean())
        return df[['date','stock',f'volumemoment{per}']]
        #构造成交量动量因子
def closeloc(dfs,per):
      df=dfs[['date','stock','close','high','low']].copy()
      df['pre']=df.groupby('stock').apply(lambda x:(x['close']-x['low'])/(x['high']-x['low'])).values
      df[f'closeloc{per}']=df.groupby('stock')['pre'].transform(lambda x:x.rolling(per).mean())
      return df[['date','stock',f'closeloc{per}']]
         #构造收盘价位置因子
def amihud(dfs,per):
      df=dfs[['date','stock','close','amount']].copy()
      df['pre']=df.groupby('stock').apply(lambda x:abs(x['close'].pct_change())/x['amount']).values
      df[f'amihud{per}']=df.groupby('stock')['pre'].transform(lambda x:x.rolling(per).mean())
      return df[['date','stock',f'amihud{per}']]
         #构造amihud因子