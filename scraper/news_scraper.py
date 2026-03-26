from newsapi import NewsApiClient
import os
from dotenv import load_dotenv
import json
from datetime import datetime, timedelta

load_dotenv()

api_key = os.getenv("NEWSAPI_KEY")
newsapi = NewsApiClient(api_key=api_key)

def fetch_india_finance_news():
    url = (
        f"https://newsdata.io/api/1/latest"
        f"?apikey={api_key}"
        f"&country=in"
        f"&category=business"
        f"&language=en"
        f"&q=Nifty OR Sensex OR RBI OR BSE OR NSE"
    )

    response = requests.get(url)
    data = response.json()

    articles = []
    for article in data.get('results', []):
        articles.append({
            'title': article.get('title'),
            'description': article.get('description'),
            'content': article.get('content'),
            'source': article.get('source_name'),
            'url': article.get('link'),
            'published_at': article.get('pubDate')
        })
    
    def fetch_india_finance_news():
        url = (
        f"https://newsdata.io/api/1/latest"
        f"?apikey={api_key}"
        f"&country=in"
        f"&category=business"
        f"&language=en"
        f"&q=Nifty OR Sensex OR RBI OR BSE OR NSE"
    )

    response = requests.get(url)
    data = response.json()

    articles = []
    for article in data.get('results', []):
        articles.append({
            'title': article.get('title'),
            'description': article.get('description'),
            'content': article.get('content'),
            'source': article.get('source_name'),
            'url': article.get('link'),
            'published_at': article.get('pubDate')
        })

    return articles

if __name__ == "__main__":
    print("Fetching Indian finance news...")
    articles = fetch_india_finance_news()
    print(f"Fetched {len(articles)} articles")

    os.makedirs("data/raw", exist_ok=True)
    filename = f"data/raw/articles_{datetime.now().strftime('%Y%m%d')}.json"
    
    with open(filename, 'w') as f:
        json.dump(articles, f, indent=2)
    
    print(f"Saved to {filename}")
    print("\nSample article:")
    print(f"Title: {articles[0]['title']}")
    print(f"Source: {articles[0]['source']}")
    print(f"Published: {articles[0]['published_at']}")