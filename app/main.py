import pandas as pd
import os
from app.services import get_summary, get_correlation
from fastapi import FastAPI

app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "API is working"}

@app.get("/companies")
def get_companies():
    files = os.listdir("data")
    
    companies = []
    
    for file in files:
        companies.append(file.replace(".csv", ""))
    
    return companies

@app.get("/data/{symbol}")
def get_stock_data(symbol: str):
    df = pd.read_csv(f"data/{symbol}.csv")
    df = df.tail(30)
    return df.to_dict(orient="records")

@app.get("/summary/{symbol}")
def summary(symbol: str):
    return get_summary(symbol)


@app.get("/compare")
def compare_stocks(symbol1: str, symbol2: str):
    df1 = pd.read_csv(f"data/{symbol1}.csv")
    df2 = pd.read_csv(f"data/{symbol2}.csv")

    # performance calculation
    growth1 = (df1['Close'].iloc[-1] - df1['Close'].iloc[0]) / df1['Close'].iloc[0]
    growth2 = (df2['Close'].iloc[-1] - df2['Close'].iloc[0]) / df2['Close'].iloc[0]

    return {
        symbol1: growth1,
        symbol2: growth2
    }

@app.get("/correlation")
def correlation(symbol1: str,symbol2: str):
    return get_correlation(symbol1 , symbol2)

