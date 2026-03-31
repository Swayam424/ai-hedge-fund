from groq import Groq
import os
import time
from dotenv import load_dotenv
from news import get_all_news

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_sentiment(company, articles):
    if not articles:
        return {"company": company, "sentiment": "NEUTRAL", "score": 5, "reason": "No news found"}
    
    headlines = "\n".join([f"- {a['title']}" for a in articles])
    
    prompt = f"""You are a financial analyst. Analyze these news headlines about {company} and return ONLY this format:
SENTIMENT: [BULLISH/BEARISH/NEUTRAL]
SCORE: [1-10 where 10 is most bullish]
REASON: [one sentence]

Headlines:
{headlines}"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    text = response.choices[0].message.content.strip()
    lines = text.split('\n')
    result = {"company": company}
    for line in lines:
        if line.startswith("SENTIMENT:"):
            result["sentiment"] = line.split(":")[1].strip()
        elif line.startswith("SCORE:"):
            try:
                result["score"] = int(line.split(":")[1].strip())
            except:
                result["score"] = 5
        elif line.startswith("REASON:"):
            result["reason"] = line.split(":", 1)[1].strip()
    return result

def analyze_all():
    all_news = get_all_news()
    results = []
    for company, articles in all_news.items():
        result = analyze_sentiment(company, articles)
        results.append(result)
        print(f"{company}: {result.get('sentiment')} (Score: {result.get('score')})")
        time.sleep(1)
    return results

if __name__ == "__main__":
    print("Analyzing sentiment with Groq...\n")
    analyze_all()
