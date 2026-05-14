# app/core/schemas.py
from pydantic import BaseModel, Field
from typing import Literal, Optional  # ✅ add Optional

class FundamentalAnalysis(BaseModel):
    business_model: str
    revenue_drivers: list[str]
    margin_trend: Literal["expanding", "stable", "compressing"]
    balance_sheet_score: int = Field(ge=1, le=10)
    key_risks: list[str]

class QuantAnalysis(BaseModel):
    pe: Optional[float] = None        # ✅ changed
    ev_ebitda: Optional[float] = None # ✅ changed
    roe: Optional[float] = None       # ✅ changed
    debt_to_equity: Optional[float] = None  # ✅ changed
    fcf_yield: Optional[float] = None # ✅ changed
    notes: str

class SentimentAnalysis(BaseModel):
    score: float = Field(ge=-1, le=1)
    drivers: list[str]
    notable_headlines: list[str]

class RiskAssessment(BaseModel):
    overall: Literal["low", "medium", "high"]
    factors: list[str]
    macro_exposure: list[str]

class InvestmentMemo(BaseModel):
    ticker: str
    rating: Literal["BUY", "HOLD", "SELL"]
    target_price: float
    thesis: str
    catalysts: list[str]
    risks: list[str]
    valuation_summary: str
    confidence: float = Field(ge=0, le=1)