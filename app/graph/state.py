from typing import Annotated, TypedDict, Optional
from langgraph.graph.message import add_messages
from app.core.schemas import (
    FundamentalAnalysis, QuantAnalysis, 
    SentimentAnalysis, RiskAssessment, InvestmentMemo
)

class FinSightState(TypedDict):
    messages: Annotated[list, add_messages]
    ticker: str
    question: str
    fundamental: Optional[FundamentalAnalysis]
    quant: Optional[QuantAnalysis]
    sentiment: Optional[SentimentAnalysis]
    risk: Optional[RiskAssessment]
    memo: Optional[InvestmentMemo]
    next: str