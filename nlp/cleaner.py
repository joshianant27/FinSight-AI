import json
import os
import re
from datetime import datetime

def clean_text(text):
    if not text:
        return ""
    text = re.sub(r'\[\\+\d+ chars\]', '', text)
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'&amp;', '&', text)
    text = re.sub(r'&nbsp;', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def is_valid_article(article):
    title = article.get('title') or ''
    description = article.get('description') or ''
    content = article.get('content') or ''
    combined = f"{title} {description} {content}"
    if len(combined.strip()) < 100:
        return False
    if not title:
        return False
    return True

def remove_duplicates(articles):
    seen_titles = set()
    unique = []
    for article in articles:
        title = article.get('title', '').lower().strip()
        if title not in seen_titles:
            seen_titles.add(title)
            unique.append(article)
    return unique

def clean_articles(articles):
    cleaned = []
    for article in articles:
        cleaned.append({
            'title': clean_text(article.get('title')),
            'description': clean_text(article.get('description')),
            'content': clean_text(article.get('content')),
            'source': article.get('source') or '',
            'url': article.get('url') or '',
            'published_at': article.get('published_at') or ''
        })
    return cleaned

if __name__ == "__main__":
    input_dir = "data/raw"
    output_dir = "data/processed"
    os.makedirs(output_dir, exist_ok=True)

    for filename in os.listdir(input_dir):
        if filename.endswith(".json"):
            filepath = os.path.join(input_dir, filename)
            with open(filepath, 'r') as f:
                articles = json.load(f)

            print(f"Raw articles: {len(articles)}")
            articles = [a for a in articles if is_valid_article(a)]
            print(f"After validity filter: {len(articles)}")
            articles = remove_duplicates(articles)
            print(f"After deduplication: {len(articles)}")
            articles = clean_articles(articles)
            print(f"Final cleaned articles: {len(articles)}")

            output_file = os.path.join(output_dir, filename.replace("raw", "cleaned"))
            with open(output_file, 'w') as f:
                json.dump(articles, f, indent=2)

            print(f"Saved to {output_file}")