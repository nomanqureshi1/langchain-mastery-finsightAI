from langchain_core.prompts import ChatPromptTemplate
from app.core.llms import get_llm
from app.core.schemas import InvestmentMemo

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a senior PM writing an investment memo. Synthesize the analyst "
     "inputs into a decisive memo with: thesis, catalysts, risks, valuation "
     "summary, rating (BUY/HOLD/SELL), target price, and confidence."),
    ("human",
     "Question: {question}\nTicker: {ticker}\n\n"
     "Fundamental: {fundamental}\n"
     "Quant: {quant}\n"
     "Sentiment: {sentiment}\n"
     "Risk: {risk}"),
])

_llm = get_llm("memo_writer").with_structured_output(InvestmentMemo)
memo_chain = prompt | _llm
