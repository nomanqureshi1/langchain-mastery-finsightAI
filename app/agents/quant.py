
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import JsonOutputParser
from app.core.llms import get_llm
from app.core.schemas import QuantAnalysis
from app.tools.market_data import get_fundamentals
from dotenv import load_dotenv

load_dotenv()

parser = JsonOutputParser(pydantic_object=QuantAnalysis)

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a quantitative analyst. "
     "ONLY return a raw JSON object. "
     "NO code, NO explanation, NO markdown, NO backticks. "
     "JUST the JSON object itself."),
    ("human",
     "Ticker: {ticker}\n"
     "Fundamentals: {fundamentals}\n\n"
     "Return ONLY this JSON structure:\n"
     "{{\n"
     '  "pe": <number or null>,\n'
     '  "ev_ebitda": <number or null>,\n'
     '  "roe": <number or null>,\n'
     '  "debt_to_equity": <number or null>,\n'
     '  "fcf_yield": <number or null>,\n'
     '  "notes": "<string>"\n'
     "}}"),
])

_llm = get_llm("analyst")

quant_chain = (
    RunnablePassthrough.assign(
        fundamentals=lambda x: get_fundamentals.invoke({"ticker": x["ticker"]}),
    )
    | prompt
    | _llm
    | parser
)