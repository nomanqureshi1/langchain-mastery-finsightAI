import os
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec
from .embeddings import embeddings

pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])

def ensure_index(name: str, dim: int = 1536):
    if name not in [i.name for i in pc.list_indexes()]:
        pc.create_index(
            name=name,
            dimension=dim,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1"),
        )

ensure_index(os.environ["PINECONE_INDEX_FILINGS"])
ensure_index(os.environ["PINECONE_INDEX_NEWS"])

filings_store = PineconeVectorStore(
    index_name=os.environ["PINECONE_INDEX_FILINGS"],
    embedding=embeddings,
)
news_store = PineconeVectorStore(
    index_name=os.environ["PINECONE_INDEX_NEWS"],
    embedding=embeddings,
)
