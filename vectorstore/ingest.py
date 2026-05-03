import json
import os
from sentence_transformers import SentenceTransformer
import chromadb
from dotenv import load_dotenv

load_dotenv()

CHROMA_PATH = "chroma_db"
COLLECTION_NAME = "india_finance_news"

def load_cleaned_articles():
    articles = []
    processed_dir = "data/processed"
    for filename in os.listdir(processed_dir):
        if filename.endswith(".json"):
            filepath = os.path.join(processed_dir, filename)
            with open(filepath, 'r') as f:
                articles.extend(json.load(f))
    return articles

def ingest_articles():
    print("Loading cleaned articles...")
    articles = load_cleaned_articles()
    print(f"Loaded {len(articles)} articles")

    print("Loading embedding model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')

    print("Setting up ChromaDB...")
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = client.get_or_create_collection(name=COLLECTION_NAME)

    documents = []
    metadatas = []
    ids = []

    for i, article in enumerate(articles):
        text = f"{article['title']}. {article['description']}. {article['content']}"
        text = text.strip()
        if not text:
            continue
        documents.append(text)
        metadatas.append({
            'title': article['title'] or '',
            'source': article['source'] or '',
            'url': article['url'] or '',
            'published_at': article['published_at'] or ''
        })
        ids.append(f"article_{i}")

    print(f"Embedding and storing {len(documents)} articles...")
    embeddings = model.encode(documents).tolist()

    collection.upsert(
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )

    print(f"Done! {len(documents)} articles stored in ChromaDB.")

if __name__ == "__main__":
    ingest_articles()