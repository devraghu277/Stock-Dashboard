import yfinance as yf
def fetch_stock_data(symbol):
    data = yf.download(symbol,period="1y")
    return data





