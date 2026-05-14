from langchain_community.embeddings import OllamaEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

# ✅ Pass it to OllamaEmbeddings
embeddings = OllamaEmbeddings(
    base_url=os.environ["OLLAMA_HOST"],  # ← pass host
    model=os.environ["EMBED_MODEL"],     # ← pass model
)