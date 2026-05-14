import hashlib
from sqlalchemy import create_engine, text
from app.core.config import Config
from app.data.loaders.sec_loader import fetch_filings, load_filing_docs
from app.data.splitters import split_10k
from app.retrieval.vectorstores import filings_store

engine = create_engine(Config.DATABASE_URL)

def init_schema():
    with engine.begin() as c:
        c.execute(text("""
        CREATE TABLE IF NOT EXISTS documents (
            id SERIAL PRIMARY KEY,
            ticker TEXT NOT NULL,
            filing_type TEXT,
            accession TEXT UNIQUE,
            sha256 TEXT,
            ingested_at TIMESTAMP DEFAULT NOW()
        );
        """))

def file_hash(text_str: str) -> str:
    return hashlib.sha256(text_str.encode("utf-8")).hexdigest()

def ingest_ticker(ticker: str, filing_types=("10-K",), count_per_type=1):  # ✅ less types, less count
    for ft in filing_types:
        fetch_filings(ticker, filing_type=ft, count=count_per_type)
        docs = load_filing_docs(ticker, filing_type=ft)
        with engine.begin() as c:
            for d in docs:
                d.page_content = d.page_content[:5000]  # ✅ slice to 5000 chars
                h = file_hash(d.page_content)
                row = c.execute(text(
                    "SELECT id FROM documents WHERE accession = :a"
                ), {"a": d.metadata["accession"]}).fetchone()
                if row:
                    continue
                c.execute(text(
                    "INSERT INTO documents (ticker, filing_type, accession, sha256) "
                    "VALUES (:t, :ft, :a, :h)"
                ), {"t": ticker, "ft": ft, "a": d.metadata["accession"], "h": h})
                chunks = split_10k([d])
                chunks = chunks[:10]                     # ✅ only first 10 chunks
                filings_store.add_documents(chunks)
        print(f"Ingested {ft} for {ticker}: {len(docs)} docs")

if __name__ == "__main__":
    init_schema()
    for t in ["AAPL", "MSFT", "NVDA", "GOOGL"]:
        ingest_ticker(t)
