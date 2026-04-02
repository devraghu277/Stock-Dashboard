import pandas as pd

def get_summary(symbol: str):
    try:
        df = pd.read_csv(f"data/{symbol}.csv")

        high = df['Close'].max()
        low = df['Close'].min()
        avg = df['Close'].mean()

        return {
            "52_week_high": high,
            "52_week_low": low,
            "average_close": avg
        }

    except FileNotFoundError:
        return {"error": "Symbol not found"}
    

def get_correlation(symbol1: str, symbol2: str):
    try:
        df1 = pd.read_csv(f"data/{symbol1}.csv")
        df2 = pd.read_csv(f"data/{symbol2}.csv")

        corr = df1['Close'].corr(df2['Close'])

        return {
            "symbol1": symbol1,
            "symbol2": symbol2,
            "correlation": round(corr, 2)
        }

    except FileNotFoundError:
        return {"error": "Symbol not found"}