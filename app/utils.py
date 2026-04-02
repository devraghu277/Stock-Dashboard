import pandas as pd
from app.data_fetch import fetch_stock_data



def process_data(df):
    df = df.reset_index()
    df.columns = df.columns.get_level_values(0)
    df.columns.name = None
    df['Date'] = pd.to_datetime(df['Date'])
    df['Daily_Return'] = (df['Close'] - df['Open']) / df['Open']
    df['MA_7'] = df['Close'].rolling(window=7).mean()

    return df

#INFY
df = fetch_stock_data("INFY.NS")
df = process_data(df)
df.to_csv("data/INFY.csv", index=False)

#tcs
df1 = fetch_stock_data("TCS.NS")
df1 = process_data(df1)
df1.to_csv("data/TCS.csv", index=False)
print(df.head())
print(df1.head())