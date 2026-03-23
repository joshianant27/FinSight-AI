# FinSight AI

> Ask anything about Indian financial markets. Get answers grounded in real, this-week news articles — with sources cited.

---

## What is FinSight AI?

FinSight AI is an AI-powered chat application that lets users ask natural language questions about Indian financial markets and receive intelligent, cited answers based on real recent news articles.

Instead of scrolling through dozens of articles on Economic Times or Moneycontrol, a user can simply ask:

- *"Why did Nifty 50 drop this week?"*
- *"What is the RBI's latest stance on interest rates?"*
- *"How is the IT sector performing this quarter?"*

FinSight AI retrieves the most relevant news articles published in the last 7 days, passes them to a large language model, and generates a concise, grounded response — with the source articles cited at the bottom.

This is not a generic chatbot. Every answer is anchored to real, recent data.

---

## Motivation

Indian retail investors and finance professionals spend hours every day manually reading news to stay informed. There is no single tool that lets you *converse* with the market news — ask follow-up questions, drill into sectors, or get a quick summary of what moved the markets today.

FinSight AI solves this. It is built for:
- Retail investors tracking Nifty 50, Sensex, and sectoral indices
- Finance students and analysts who need quick, sourced answers
- Anyone who wants to understand what is happening in Indian markets without information overload

---

## Features

### Current (Sprint 1)
- Natural language Q&A about Indian financial markets
- Answers grounded in real news articles from the past 7 days
- Sources cited with every response
- Clean, simple chat interface

### Roadmap
- **Sprint 2** — Sentiment dashboard: bullish/bearish meter by sector
- **Sprint 3** — FinBERT-powered sentiment scoring on article batches
- **Sprint 4** — Nifty 50 direction prediction using XGBoost/LightGBM with sentiment + macro features
- **Sprint 5** — Globe visualization: click any country to see market sentiment

---

## Tech Stack

| Layer | Tool | Purpose |
|---|---|---|
| News Data | NewsAPI + RSS Feeds | Fetch last 7 days of Indian financial news |
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2` | Convert articles into vector representations |
| Vector Store | ChromaDB | Store and retrieve article embeddings |
| Orchestration | LangChain | RAG pipeline — retrieve relevant chunks, pass to LLM |
| LLM Inference | Groq API (Llama 3) | Generate answers from retrieved context |
| UI | Streamlit | Chat interface |
| Deployment | HuggingFace Spaces | Free, live, shareable URL |
| Version Control | GitHub | Full commit history |

All tools are free and open source. No paid APIs required to run this project.

---

## Architecture
```
News Sources (NewsAPI, RSS)
        |
        v
   Article Scraper
        |
        v
  Embedding Model (sentence-transformers)
        |
        v
   ChromaDB (Vector Store)
        |
   User Query
        |
        v
  LangChain RAG Pipeline
  (retrieves top-k relevant articles)
        |
        v
  Groq API — Llama 3
  (generates grounded answer)
        |
        v
  Streamlit Chat UI
  (displays answer + cited sources)
```

---

## Project Structure
```
finsight-ai/
├── data/
│   ├── raw/              # Raw scraped articles
│   └── processed/        # Cleaned, chunked articles
├── scraper/              # News fetching scripts
│   └── __init__.py
├── nlp/                  # Embedding and sentiment logic
│   └── __init__.py
├── vectorstore/          # ChromaDB setup and retrieval
│   └── __init__.py
├── ui/                   # Streamlit app
├── notebooks/            # EDA and experimentation
├── requirements.txt
├── .env                  # API keys (not committed)
└── README.md
```

---

## Getting Started

### Prerequisites
- Python 3.9+
- A free [NewsAPI key](https://newsapi.org)
- A free [Groq API key](https://console.groq.com)

### Installation
```bash
git clone https://github.com/joshianant27/FinSight-AI.git
cd FinSight-AI
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file in the root directory:
```
NEWSAPI_KEY=your_newsapi_key_here
GROQ_API_KEY=your_groq_api_key_here
```

### Run the app
```bash
streamlit run ui/app.py
```

---

## Development Methodology

This project is built using Agile methodology with 2-week sprints. Each sprint includes:
- Sprint planning with defined user stories and story points
- Daily progress tracked via GitHub commits
- Sprint retrospectives to improve the process

This simulates a real production engineering environment and ensures the project is built iteratively with working software at the end of every sprint.

---

## Author

**Anant Joshi** — Data Scientist
- GitHub: [@joshianant27](https://github.com/joshianant27)
