# app/core/llms.py
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

def get_llm(role: str):
    if role == "router":
        # Fast + cheap
        return ChatGroq(model="llama-3.1-8b-instant", temperature=0)
    if role == "analyst":
        # Best for structured output
        return ChatGroq(model="meta-llama/llama-4-scout-17b-16e-instruct", temperature=0.2)
    if role == "memo_writer":
        # Best reasoning
        return ChatGroq(model="llama-3.3-70b-versatile", temperature=0.3)
    if role == "fast_extraction":
        return ChatGroq(model="llama-3.1-8b-instant", temperature=0)
    raise ValueError(f"Unknown role: {role}")