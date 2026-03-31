import requests
import os
from dotenv import load_dotenv

load_dotenv()
WEBHOOK = os.getenv("DISCORD_WEBHOOK")

def send_report(stocks, sentiments, decisions):
    bullish = [s for s in sentiments if s.get('sentiment') == 'BULLISH']
    bearish = [s for s in sentiments if s.get('sentiment') == 'BEARISH']
    
    report = f"""
**AI Hedge Fund — Daily Report**

**Market Summary**
Total stocks analyzed: {len(stocks)}
Bullish: {len(bullish)} | Bearish: {len(bearish)} | Neutral: {len(sentiments) - len(bullish) - len(bearish)}

**Top Movers**
"""
    sorted_stocks = sorted(stocks, key=lambda x: x['change_pct'])
    for s in sorted_stocks[:3]:
        report += f"📉 {s['symbol']}: ₹{s['price']} ({s['change_pct']}%)\n"
    for s in sorted_stocks[-2:]:
        report += f"📈 {s['symbol']}: ₹{s['price']} ({s['change_pct']}%)\n"

    report += f"\n**AI Decisions**\n{decisions}"

    payload = {"content": report}
    r = requests.post(WEBHOOK, json=payload)
    if r.status_code == 204:
        print("Report sent to Discord!")
    else:
        print(f"Failed: {r.status_code}")

if __name__ == "__main__":
    from stocks import get_all_stocks
    from sentiment import analyze_all
    from fund_manager import make_decisions
    stocks = get_all_stocks()
    sentiments = analyze_all()
    decisions = make_decisions(stocks, sentiments)
    send_report(stocks, sentiments, decisions)