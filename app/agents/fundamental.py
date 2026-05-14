from langchain_core.runnables import RunnablePassthrough, RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from app.core.llms import get_llm
from app.retrieval.retrievers import get_filings_retriever
from app.core.schemas import FundamentalAnalysis

def format_docs(docs):
    return "\n\n".join(
        f"[{d.metadata.get('section_title', '?')}] {d.page_content}"
        for d in docs
    )

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a fundamental equity analyst. Be quantitative and skeptical."),
    ("human",
     "Ticker: {ticker}\nQuestion: {question}\n\n"
     "Filings context:\n{context}\n\n"
     "Produce a structured fundamental analysis."),
])

def build_fundamental_chain(bm25_corpus):
    retriever = get_filings_retriever(bm25_corpus)
    llm = get_llm("analyst").with_structured_output(FundamentalAnalysis)

    return (
        {
            "context": (lambda x: x["question"]) | retriever | format_docs,
            "question": lambda x: x["question"],
            "ticker": lambda x: x["ticker"],
        }
        | prompt
        | llm
    )
