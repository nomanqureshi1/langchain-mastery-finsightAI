import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
    LANGCHAIN_API_KEY = os.environ["LANGCHAIN_API_KEY"]
    PINECONE_API_KEY = os.environ["PINECONE_API_KEY"]
    PINECONE_INDEX_FILINGS = os.environ.get("PINECONE_INDEX_FILINGS", "finsight-filings")
    PINECONE_INDEX_NEWS = os.environ.get("PINECONE_INDEX_NEWS", "finsight-news")
    DATABASE_URL = os.environ["DATABASE_URL"]
    REDIS_URL = os.environ["REDIS_URL"]
    SEC_USER_AGENT = os.environ.get("SEC_USER_AGENT", "FinSight research@finsight.local")
