from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from app.core.llms import get_llm
from app.core.schemas import RiskAssessment
from app.tools.retrieval_tools import search_filings

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a risk analyst. Identify company-specific risks from the 10-K "
     "Item 1A section and macro risk exposure from MD&A. Be specific."),
    ("human",
     "Ticker: {ticker}\nQuestion: {question}\n\nRelevant filing passages:\n{filings}"),
])

_llm = get_llm("analyst").with_structured_output(RiskAssessment)

risk_chain = (
    RunnablePassthrough.assign(
        filings=lambda x: search_filings.invoke({
            "query": f"risk factors {x['question']}",
            "ticker": x["ticker"],
        })
    )
    | prompt
    | _llm
)
