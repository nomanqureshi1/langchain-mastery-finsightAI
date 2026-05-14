from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from app.core.llms import get_llm
from app.core.schemas import SentimentAnalysis
from app.tools.retrieval_tools import search_news

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a market sentiment analyst. From recent news headlines and "
     "articles, score sentiment on [-1, +1], list main drivers, "
     "and pick notable headlines."),
    ("human", "Ticker: {ticker}\n\nNews:\n{news}"),
])

_llm = get_llm("analyst").with_structured_output(SentimentAnalysis)

sentiment_chain = (
    RunnablePassthrough.assign(
        news=lambda x: search_news.invoke({"query": x["ticker"], "ticker": x["ticker"]})
    )
    | prompt
    | _llm
)
