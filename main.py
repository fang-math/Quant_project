import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import akshare as ak
#我使用的csv文档都是
symbols = [    "sh600519", "sz000858", "sh600036", "sh601398",    "sz000001", "sh601318", "sh600030", "sz300750",    "sh688981", "sz002594", "sz300059", "sh600276",    "sz300760", "sh600900", "sh601012", "sh600031",    "sh601100", "sh600309", "sh600887", "sh600104",    "sz000333", "sz000651", "sh601888", "sh600809",    "sz002415", "sh601899", "sh600028", "sh601088",    "sh600050", "sh688111"]
dfs=[]
for symbol in symbols:
    df=pd.read_csv(f'data/{symbol}.csv')
    df['date']=pd.to_datetime(df['date'])
    dfs.append(df)
dfs=pd.concat(dfs,axis=0,ignore_index=True)
dfs['future']=dfs.groupby('stock')['close'].shift(-2)/dfs.groupby('stock')['open'].shift(-1)-1
for i in range(1,6):
    

    dfs[f'moment{i}']=dfs.groupby('stock')['close'].pct_change(i)
    rankic=dfs.groupby('date').apply(lambda x: x[f'moment{i}'].corr(x['future'],method='spearman'))
    ic_mean=rankic.mean()
    ic_std=rankic.std()
    ic_positive=(rankic>0).mean()


    print(f'moment {i} :mean:{ic_mean},std:{ic_std},positive rate:{ic_positive}\n')



