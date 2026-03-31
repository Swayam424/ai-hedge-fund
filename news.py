import requests
import os
from dotenv import load_dotenv

load_dotenv()
NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")

COMPANIES = [
    "Reliance Industries",
    "TCS",
    "Infosys",
    "HDFC Bank",
    "Maruti Suzuki",
    "Wipro",
    "Adani Enterprises",
    "Bajaj Finance",
    "SBI",
    "ICICI Bank"
]

def get_news(company):
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": f"{company} stock India",
        "apiKey": NEWSAPI_KEY,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 3
    }
    r = requests.get(url, params=params)
    data = r.json()
    articles = []
    for article in data.get("articles", []):
        articles.append({
            "title": article["title"],
            "description": article.get("description", ""),
        })
    return articles

def get_all_news():
    all_news = {}
    for company in COMPANIES:
        articles = get_news(company)
        all_news[company] = articles
        print(f"{company}: {len(articles)} articles found")
    return all_news

if __name__ == "__main__":
    print("Fetching financial news...\n")
    get_all_news()