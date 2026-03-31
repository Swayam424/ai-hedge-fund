import yfinance as yf
from datetime import datetime

WATCHLIST = [
    "RELIANCE.NS",
    "TCS.NS", 
    "INFY.NS",
    "HDFCBANK.NS",
    "MARUTI.NS",
    "WIPRO.NS",
    "ADANIENT.NS",
    "BAJFINANCE.NS",
    "SBIN.NS",
    "ICICIBANK.NS"
]

def get_stock_data(symbol):
    stock = yf.Ticker(symbol)
    hist = stock.history(period="5d")
    if hist.empty:
        return None
    latest = hist.iloc[-1]
    prev = hist.iloc[-2]
    change = ((latest['Close'] - prev['Close']) / prev['Close']) * 100
    return {
        "symbol": symbol,
        "price": round(latest['Close'], 2),
        "change_pct": round(change, 2),
        "volume": int(latest['Volume']),
        "high": round(latest['High'], 2),
        "low": round(latest['Low'], 2)
    }

def get_all_stocks():
    results = []
    for symbol in WATCHLIST:
        data = get_stock_data(symbol)
        if data:
            results.append(data)
            print(f"{symbol}: ₹{data['price']} ({data['change_pct']}%)")
    return results

if __name__ == "__main__":
    print("Fetching Indian stock data...\n")
    get_all_stocks()