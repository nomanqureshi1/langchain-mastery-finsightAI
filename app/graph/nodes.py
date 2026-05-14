from app.core.llms import get_llm
from app.core.schemas import InvestmentMemo
from app.agents.quant import quant_chain
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import Literal
from dotenv import load_dotenv

load_dotenv()

class Route(BaseModel):
    next: Literal["quant", "memo_writer", "FINISH"]
    reason: str

router_llm = get_llm("router").with_structured_output(
    Route, method="json_mode"
)

SUPERVISOR_PROMPT = ChatPromptTemplate.from_messages([
    ("system",
     "You are a supervisor. Decide who to call next.\n"
     "Agents: quant, memo_writer\n"
     "Rules:\n"
     "- If quant not done → call quant\n"
     "- If quant done but memo not done → call memo_writer\n"
     "- If memo done → FINISH\n"
     "Return ONLY JSON with two fields: "
     "next (one of: quant, memo_writer, FINISH) "  # ✅ no curly braces
     "and reason (why you chose it)."),
    ("human",
     "Question: {question}\nTicker: {ticker}\n"
     "quant_done={quant_done}, memo_done={memo_done}"),
])

def supervisor_node(state):
    decision = (SUPERVISOR_PROMPT | router_llm).invoke({
        "question": state["question"],
        "ticker": state["ticker"],
        "quant_done": state.get("quant") is not None,
        "memo_done": state.get("memo") is not None,
    })
    return {"next": decision.next}

def quant_node(state):
    result = quant_chain.invoke({
        "ticker": state["ticker"],
        "question": state["question"],
    })
    from app.core.schemas import QuantAnalysis
    return {"quant": QuantAnalysis(**result)}

def memo_node(state):
    llm = get_llm("memo_writer")
    prompt = ChatPromptTemplate.from_messages([
        ("system",
         "You are a senior analyst writing an investment memo. "
         "Return ONLY a JSON object with fields: "
         "ticker, rating (BUY/HOLD/SELL), target_price (float), "
         "thesis, catalysts (list), risks (list), "
         "valuation_summary, confidence (0-1 float). "
         "NO explanation, NO code, JUST JSON."),
        ("human",
         "Ticker: {ticker}\nQuestion: {question}\n"
         "Quant Analysis: {quant}"),
    ])
    from langchain_core.output_parsers import JsonOutputParser
    parser = JsonOutputParser(pydantic_object=InvestmentMemo)
    chain = prompt | llm | parser
    result = chain.invoke({
        "ticker": state["ticker"],
        "question": state["question"],
        "quant": state["quant"],
    })
    return {"memo": InvestmentMemo(**result)}