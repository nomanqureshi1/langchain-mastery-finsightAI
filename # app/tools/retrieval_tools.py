
from langchain_core.tools import tool
from typing import Optional

@tool
def search_filings(query: str, ticker: Optional[str] = None) -> str:
    """Search SEC filings for passages."""
    from app.retrieval.vectorstores import filings_store
    docs = filings_store.similarity_search(query, k=5)
    return "\n\n".join(d.page_content for d in docs)

@tool
def search_news(query: str, ticker: Optional[str] = None) -> str:
    """Search recent news."""
    from app.retrieval.vectorstores import news_store
    docs = news_store.similarity_search(query, k=5)
    return "\n\n".join(d.page_content for d in docs)