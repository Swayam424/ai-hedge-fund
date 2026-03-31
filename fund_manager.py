from groq import Groq
import os
from dotenv import load_dotenv
from stocks import get_all_stocks
from sentiment import analyze_all

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def make_decisions(stocks, sentiments):
    stock_summary = "\n".join([
        f"{s['symbol']}: ₹{s['price']} ({s['change_pct']}% today)"
        for s in stocks
    ])
    
    sentiment_summary = "\n".join([
        f"{s['company']}: {s.get('sentiment','NEUTRAL')} score={s.get('score',5)} — {s.get('reason','')}"
        for s in sentiments
    ])
    
    prompt = f"""You are a hedge fund manager managing ₹10,00,000 paper money portfolio of Indian stocks.

Current Stock Prices:
{stock_summary}

AI Sentiment Analysis:
{sentiment_summary}

Based on price movements and sentiment, give me exactly 3 trade decisions.
Format each decision as:
ACTION: [BUY/SELL/HOLD]
STOCK: [symbol]
AMOUNT: [amount in rupees]
REASON: [one sentence]
---"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print("Fetching stock data...\n")
    stocks = get_all_stocks()
    print("\nAnalyzing sentiment...\n")
    sentiments = analyze_all()
    print("\nFund manager making decisions...\n")
    decisions = make_decisions(stocks, sentiments)
    print(decisions)
