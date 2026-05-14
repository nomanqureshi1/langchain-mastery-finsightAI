# 🚀 FinSight AI — Equity Research & Investment Intelligence Platform

> An industry-grade AI system that reads SEC filings, fetches live market data, and produces professional investment memos using LangChain, LangGraph, and multi-agent workflows.

---

## 📌 What It Does

Type a stock ticker and a question → get a professional **BUY/HOLD/SELL** investment memo in seconds.

```
You:  "Should we invest in NVDA?"
         ↓
FinSight reads SEC filings + live market data
         ↓
AI analysts process everything
         ↓
Professional investment memo ✅
```

---

## 🏗️ Architecture

```
User (Streamlit UI / API)
         ↓
  Strategist (LangGraph Supervisor)
         ↓
  ┌──────────────────────────┐
  │  Quant Agent             │  → yfinance (live data)
  │  Fundamental Agent       │  → SEC EDGAR (filings)
  │  Sentiment Agent         │  → News search
  │  Risk Agent              │  → SEC filings
  └──────────────────────────┘
         ↓
  Memo Writer → Investment Memo (BUY/HOLD/SELL)
         ↓
  Storage:
  • Pinecone  → vector embeddings
  • PostgreSQL → metadata
  • Redis      → memory/cache
  • Ollama     → local embeddings
```

---

## 🧠 Tech Stack

| Component | Technology |
|---|---|
| LLM | Groq (llama-3.3-70b, llama-3.1-8b) |
| Embeddings | Ollama (nomic-embed-text) — local, free |
| Vector Store | Pinecone |
| Agent Framework | LangGraph |
| Chain Framework | LangChain LCEL |
| Observability | LangSmith |
| Database | PostgreSQL |
| Cache / Memory | Redis |
| Market Data | yfinance |
| SEC Filings | SEC EDGAR (US Government) |
| UI | Streamlit |
| API | FastAPI + LangServe |

---

## 📁 Project Structure

```
finsight-ai/
├── app/
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py          # env vars
│   │   ├── llms.py            # model registry
│   │   ├── prompts.py         # prompt templates
│   │   └── schemas.py         # Pydantic output schemas
│   ├── data/
│   │   ├── __init__.py
│   │   ├── loaders/
│   │   │   ├── __init__.py
│   │   │   └── sec_loader.py  # EDGAR downloader
│   │   ├── splitters.py       # 10-K aware chunking
│   │   └── ingestion.py       # full ingestion pipeline
│   ├── retrieval/
│   │   ├── __init__.py
│   │   ├── embeddings.py      # Ollama embeddings
│   │   ├── vectorstores.py    # Pinecone stores
│   │   └── retrievers.py      # hybrid retriever
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── market_data.py     # yfinance tools
│   │   ├── retrieval_tools.py # search tools
│   │   └── calculator.py      # math tool
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── quant.py           # quant analyst
│   │   ├── fundamental.py     # fundamental analyst
│   │   ├── sentiment.py       # sentiment analyst
│   │   ├── risk.py            # risk analyst
│   │   └── memo_writer.py     # memo writer
│   ├── graph/
│   │   ├── __init__.py
│   │   ├── state.py           # LangGraph state
│   │   ├── nodes.py           # graph nodes
│   │   └── strategist.py      # supervisor graph
│   ├── api/
│   │   ├── __init__.py
│   │   └── server.py          # FastAPI + LangServe
│   └── memory/
│       ├── __init__.py
│       └── session.py         # Redis memory
├── notebooks/
│   └── walkthrough.ipynb      # step by step notebook
├── ui.py                      # Streamlit UI
├── .env                       # environment variables
└── requirements.txt
```

---

## ⚙️ Prerequisites

- Python 3.9+
- Docker (for Ollama, PostgreSQL, Redis)
- Groq API key (free)
- Pinecone API key (free tier)
- LangSmith API key (free tier)

---

## 🚀 Setup

### 1. Clone and install

```bash
git clone <your-repo>
cd finsight-ai
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Create `.env` file

```env
# Groq LLM (free)
GROQ_API_KEY=gsk_...

# LangSmith Observability (free)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=lsv2_...
LANGCHAIN_PROJECT=finsight-ai

# Pinecone Vector Store (free tier)
PINECONE_API_KEY=pcsk_...
PINECONE_INDEX_FILINGS=finsight-filings
PINECONE_INDEX_NEWS=finsight-news

# PostgreSQL
DATABASE_URL=postgresql://postgres:admin@localhost:5432/finsight

# Redis
REDIS_URL=redis://localhost:6379

# Ollama (local embeddings)
OLLAMA_HOST=http://localhost:11434
EMBED_MODEL=nomic-embed-text

# SEC EDGAR (your name + email)
SEC_USER_AGENT="Your Name your@email.com"
```

### 3. Start Docker services

```bash
# PostgreSQL
docker run -d --name postgres \
  -e POSTGRES_DB=finsight \
  -e POSTGRES_PASSWORD=admin \
  -p 5432:5432 postgres:16

# Redis
docker run -d --name redis \
  -p 6379:6379 redis:7

# Ollama
docker run -d --name ollama \
  -p 11434:11434 ollama/ollama

# Pull embedding model
docker exec ollama ollama pull nomic-embed-text
```

### 4. Initialize database

```python
from app.data.ingestion import init_schema
init_schema()
```

### 5. Ingest a company

```python
from app.data.ingestion import ingest_ticker
ingest_ticker("NVDA", filing_types=("10-K",), count_per_type=1)
```

---

## 🎯 Running the Project

### Option 1 — Streamlit UI (easiest)

```bash
streamlit run ui.py
```
Open `http://localhost:8501`

### Option 2 — Jupyter Notebook

```bash
jupyter notebook notebooks/walkthrough.ipynb
```

### Option 3 — FastAPI

```bash
uvicorn app.api.server:app --reload --port 8000
```
Open `http://localhost:8000/docs`

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/memo` | Generate investment memo |
| GET | `/health` | Health check |
| POST | `/strategist/invoke` | LangServe invoke |
| POST | `/strategist/stream` | LangServe streaming |
| GET | `/strategist/playground` | LangServe UI |

### Example Request

```bash
curl -X POST http://localhost:8000/api/v1/memo \
  -H "Content-Type: application/json" \
  -d '{"ticker":"NVDA","question":"Should we buy?","session_id":"demo"}'
```

### Example Response

```json
{
  "ticker": "NVDA",
  "rating": "BUY",
  "target_price": 650.0,
  "thesis": "NVIDIA's strong position in AI and datacenter markets...",
  "catalysts": ["Growing AI demand", "Gaming market expansion"],
  "risks": ["High valuation", "Competition from AMD"],
  "valuation_summary": "Premium multiple justified by growth...",
  "confidence": 0.8
}
```

---

## 📊 Data Sources

| Data | Source | Cost |
|---|---|---|
| 10-K, 10-Q, 8-K filings | SEC EDGAR (US Government) | Free forever |
| Stock price | yfinance (Yahoo Finance) | Free |
| P/E, ROE, margins | yfinance | Free |
| Embeddings | Ollama (local) | Free |
| LLM inference | Groq | Free tier |

---

## 🧩 LangChain Concepts Used

| Concept | Where used |
|---|---|
| LCEL chains | All agents |
| ChatPromptTemplate | All prompts |
| Pydantic structured output | Agent outputs |
| RunnableParallel | Fan-out analysts |
| RunnablePassthrough | Chain composition |
| ParentDocumentRetriever | Filing retrieval |
| EnsembleRetriever | Hybrid BM25 + vector |
| SelfQueryRetriever | Metadata filtering |
| ContextualCompression | Reranking |
| LangGraph StateGraph | Supervisor agent |
| MemorySaver | Conversation state |
| RunnableWithMessageHistory | Session memory |
| LangSmith tracing | Observability |
| JsonOutputParser | Output parsing |
| Tool decorator | Market data tools |

---

## 🐛 Troubleshooting

### Ollama not connecting
```bash
# Check Ollama is running
docker ps | grep ollama
# Pull model again
docker exec ollama ollama pull nomic-embed-text
```

### Pinecone dimension mismatch
```
nomic-embed-text = 768 dimensions
text-embedding-3-small = 1536 dimensions
Make sure index dimension matches your embedding model.
```

### Groq model errors
```python
# Use these working models
"llama-3.1-8b-instant"              # router
"meta-llama/llama-4-scout-17b-16e-instruct"  # analyst
"llama-3.3-70b-versatile"           # memo writer
```

### Python 3.9 type errors
```python
# ❌ Python 3.10+ only
x: float | None

# ✅ Python 3.9 fix
from typing import Optional
x: Optional[float] = None
```

### JSON parsing errors
```
Add "Return ONLY JSON" to system prompt.
No code, no explanation, no markdown.
```

---

## 📈 Example Output

```json
{
  "ticker": "NVDA",
  "rating": "BUY",
  "target_price": 650.0,
  "thesis": "NVIDIA leads in AI computing infrastructure with dominant GPU market share.",
  "catalysts": [
    "Surging demand for AI training infrastructure",
    "Data center revenue growing 200%+ YoY",
    "Expanding into automotive and robotics"
  ],
  "risks": [
    "Valuation at 47x PE is stretched",
    "Export restrictions to China",
    "AMD and Intel closing the gap"
  ],
  "valuation_summary": "High PE justified by 80%+ gross margins and AI tailwinds.",
  "confidence": 0.8
}
```

---

## 🗺️ Roadmap

- [ ] Add Fundamental analyst (full SEC RAG)
- [ ] Add Sentiment analyst (news search)
- [ ] Add Risk analyst (Item 1A retrieval)
- [ ] Add LangSmith evaluation dataset
- [ ] Add streaming to Streamlit UI
- [ ] Add multi-ticker comparison
- [ ] Add portfolio-level analysis
- [ ] Docker compose for full stack

---

## 📚 What You Learn Building This

- LangChain LCEL composition
- LangGraph multi-agent supervisor
- Hybrid retrieval (BM25 + vector + rerank)
- Structured outputs with Pydantic
- SEC EDGAR data ingestion
- Production memory with Redis
- LangSmith observability
- FastAPI + LangServe deployment

---

## 🙏 Built With

- [LangChain](https://langchain.com)
- [LangGraph](https://langchain-ai.github.io/langgraph/)
- [LangSmith](https://smith.langchain.com)
- [Groq](https://groq.com)
- [Pinecone](https://pinecone.io)
- [Ollama](https://ollama.com)
- [SEC EDGAR](https://www.sec.gov/edgar)
- [yfinance](https://pypi.org/project/yfinance/)
- [Streamlit](https://streamlit.io)

---

*Built as a capstone LangChain learning project — industry-grade patterns, real data, real agents.*
