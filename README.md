# 📊 Stock Intelligence Dashboard

## 🚀 Overview
A full-stack stock data analysis dashboard built using FastAPI and Chart.js.  
The system fetches stock data, processes it, and provides insights through APIs and an interactive UI.

---

## ⚙️ Features

### 🔹 Data Processing
- Fetch stock data using yfinance  
- Clean and preprocess using pandas  
- Metrics:
  - Daily Returns  
  - Moving Average (MA_7)  

---

### 🔹 REST APIs (FastAPI)

- `/companies` → List available companies  
- `/data/{symbol}` → Last 30 days data  
- `/summary/{symbol}` → High, Low, Average  
- `/compare?symbol1=INFY&symbol2=TCS` → Compare performance  
- `/correlation?symbol1=INFY&symbol2=TCS` → Correlation between stocks  

---

### 📊 Dashboard
- Built using HTML, JavaScript, and Chart.js  
- Interactive stock price visualization  
- Clean UI with centered layout  
- Real-time API integration  

---

## 🛠️ Tech Stack

- Python (FastAPI)  
- Pandas  
- yfinance  
- HTML, JavaScript  
- Chart.js  

---

## ▶️ How to Run

```bash
git clone <your-repo-link>
cd Stock-Dashboard
pip install -r requirements.txt
uvicorn app.main:app --reload