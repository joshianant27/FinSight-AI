import os
from sentence_transformers import SentenceTransformer
import chromadb
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

CHROMA_PATH = "chroma_db"
COLLECTION_NAME = "india_finance_news"

model = SentenceTransformer('all-MiniLM-L6-v2')
client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_or_create_collection(name=COLLECTION_NAME)
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def retrieve_relevant_articles(query, top_k=5):
    query_embedding = model.encode([query]).tolist()
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )
    articles = []
    for i in range(len(results['documents'][0])):
        articles.append({
            'content': results['documents'][0][i],
            'metadata': results['metadatas'][0][i]
        })
    return articles

def generate_answer(query, articles):
    context = ""
    for i, article in enumerate(articles):
        context += f"\nArticle {i+1} ({article['metadata']['source']}):\n"
        context += f"{article['content'][:500]}\n"

    prompt = f"""You are FinSight AI, an expert on Indian financial markets.
Answer the user's question based ONLY on the news articles provided below.
If the articles don't contain enough information, say so honestly.
Always mention which sources you used.

News Articles:
{context}

User Question: {query}

Answer:"""

    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )
    return response.choices[0].message.content

def ask(query):
    print(f"\nQuestion: {query}")
    print("Retrieving relevant articles...")
    articles = retrieve_relevant_articles(query)
    print(f"Found {len(articles)} relevant articles")
    print("Generating answer...\n")
    answer = generate_answer(query, articles)
    print(f"Answer:\n{answer}")
    print("\nSources:")
    for article in articles:
        print(f"- {article['metadata']['title']} ({article['metadata']['source']})")
    return answer

if __name__ == "__main__":
    ask("What is happening with Nifty 50 this week?")