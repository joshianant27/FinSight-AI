from newsapi import NewsApiClient
import os
from dotenv import load_dotenv
import json
from datetime import datetime, timedelta

load_dotenv()

api_key = os.getenv("NEWSAPI_KEY")
newsapi = NewsApiClient(api_key=api_key)

def fetch_india_finance_news(days_back=7):
    from_date = (datetime.now() - timedelta(days=days_back)).strftime('%Y-%m-%d')
    to_date = datetime.now().strftime('%Y-%m-%d')

    response = newsapi.get_everything(
        q='India stock market OR Nifty OR Sensex OR BSE OR NSE OR RBI',
        language='en',
        from_param=from_date,
        to=to_date,
        sort_by='publishedAt',
        page_size=50
    )

    articles = []
    for article in response['articles']:
        articles.append({
            'title': article['title'],
            'description': article['description'],
            'content': article['content'],
            'source': article['source']['name'],
            'url': article['url'],
            'published_at': article['publishedAt']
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