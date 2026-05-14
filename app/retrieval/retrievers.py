from langchain.retrievers.self_query.base import SelfQueryRetriever
from langchain.retrievers import EnsembleRetriever, ContextualCompressionRetriever, ParentDocumentRetriever
from langchain.retrievers.document_compressors import CrossEncoderReranker
from langchain_community.cross_encoders import HuggingFaceCrossEncoder
from langchain_community.retrievers import BM25Retriever
from langchain.storage import RedisStore
from langchain.chains.query_constructor.schema import AttributeInfo

from langchain_ollama import OllamaEmbeddings          # ✅ changed
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
import os

load_dotenv()

# ✅ Ollama local embeddings
embeddings = OllamaEmbeddings(
    base_url=os.environ["OLLAMA_HOST"],
    model=os.environ["EMBED_MODEL"],
)

from .vectorstores import filings_store

# 1. Parent-Document for context expansion
parent_store = RedisStore(
    redis_url=os.environ["REDIS_URL"],
    namespace="finsight:parents"
)
from langchain.storage._lc_store import create_kv_docstore
parent_docstore = create_kv_docstore(parent_store)

parent_retriever = ParentDocumentRetriever(
    vectorstore=filings_store,
    docstore=parent_docstore,
    child_splitter=RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=50),
    parent_splitter=RecursiveCharacterTextSplitter(chunk_size=2000, chunk_overlap=200),
)

# 2. Self-query for metadata filters
metadata_field_info = [
    AttributeInfo(name="ticker", description="Stock ticker", type="string"),
    AttributeInfo(name="filing_type", description="10-K, 10-Q, 8-K", type="string"),
    AttributeInfo(name="item", description="SEC item number like 1A, 7", type="string"),
    AttributeInfo(name="section_title", description="Section header text", type="string"),
]
from langchain_groq import ChatGroq

sq_retriever = SelfQueryRetriever.from_llm(
    llm=ChatGroq(model="llama-3.1-8b-instant", temperature=0),  # ✅ Groq
    vectorstore=filings_store,
    document_contents="SEC filing chunks",
    metadata_field_info=metadata_field_info,
)

# 3. BM25
def build_bm25(docs):
    r = BM25Retriever.from_documents(docs)
    r.k = 10
    return r

# 4. Reranker
reranker = CrossEncoderReranker(
    model=HuggingFaceCrossEncoder(model_name="BAAI/bge-reranker-base"),
    top_n=5,
)

# 5. Final retriever
def get_filings_retriever(bm25_corpus):
    hybrid = EnsembleRetriever(
        retrievers=[build_bm25(bm25_corpus), sq_retriever],
        weights=[0.3, 0.7],
    )
    return ContextualCompressionRetriever(
        base_compressor=reranker,
        base_retriever=hybrid,
    )