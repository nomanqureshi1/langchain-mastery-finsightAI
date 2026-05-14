
from langchain_core.tools import tool
from typing import Optional
import yfinance as yf

@tool
def get_price(ticker: str) -> dict:
    """Get the latest price for a stock ticker."""
    t = yf.Ticker(ticker)
    info = t.fast_info
    return {
        "ticker": ticker,
        "last_price": info.last_price,
        "previous_close": info.previous_close,
    }

@tool
def get_fundamentals(ticker: str) -> dict:
    """Get fundamentals for a stock ticker."""
    t = yf.Ticker(ticker)
    info = t.info
    return {
        "market_cap": info.get("marketCap"),
        "trailing_pe": info.get("trailingPE"),
        "forward_pe": info.get("forwardPE"),
        "return_on_equity": info.get("returnOnEquity"),
        "debt_to_equity": info.get("debtToEquity"),
        "profit_margin": info.get("profitMargins"),
    }