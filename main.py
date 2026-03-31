import schedule
import time
from stocks import get_all_stocks
from sentiment import analyze_all
from fund_manager import make_decisions
from reporter import send_report

def run_hedge_fund():
    print("Running AI Hedge Fund...")
    stocks = get_all_stocks()
    sentiments = analyze_all()
    decisions = make_decisions(stocks, sentiments)
    send_report(stocks, sentiments, decisions)
    print("Done!")

schedule.every().day.at("09:30").do(run_hedge_fund)

print("Scheduler started — runs daily at 9:30 AM")
print("Press Ctrl+C to stop")

run_hedge_fund()

while True:
    schedule.run_pending()
    time.sleep(60)
