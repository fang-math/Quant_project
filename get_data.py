import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import akshare as ak
def get_data(symbol):
    df=ak.stock_zh_a_hist_tx(symbol=symbol,start_date='20210101',end_date='20261207',adjust='qfq')
    df['date']=pd.to_datetime(df['date'])
    df['stock']=symbol
    df=df.sort_index()
    df=df.reset_index(drop=True)
    return df
symbols = [    "sh600519", "sz000858", "sh600036", "sh601398",    "sz000001", "sh601318", "sh600030", "sz300750",    "sh688981", "sz002594", "sz300059", "sh600276",    "sz300760", "sh600900", "sh601012", "sh600031",    "sh601100", "sh600309", "sh600887", "sh600104",    "sz000333", "sz000651", "sh601888", "sh600809",    "sz002415", "sh601899", "sh600028", "sh601088",    "sh600050", "sh688111"]
for i,symbol in enumerate(symbols):
    try:
        df=get_data(symbol)
        df.to_csv(f'data/{symbol}.csv',index=False,encoding='utf-8')
        print(f'{i+1}/{len(symbols)} {symbol} done')
    except Exception as e:
        print(f'{i+1}/{len(symbols)} {symbol} failed: {e}')

