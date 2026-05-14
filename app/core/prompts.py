from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

FUNDAMENTAL_ANALYST = ChatPromptTemplate.from_messages([
    ("system",
     "You are a fundamental equity analyst. Given filings and market data, "
     "produce a structured analysis covering: business model, revenue drivers, "
     "margins, balance sheet health, and key risks. Cite specific numbers. "
     "Be skeptical and quantitative."),
    MessagesPlaceholder("chat_history", optional=True),
    ("human",
     "Ticker: {ticker}\n"
     "Question: {question}\n\n"
     "Filings context:\n{context}\n\n"
     "Market data:\n{market_data}"),
])

QUANT_ANALYST = ChatPromptTemplate.from_messages([
    ("system",
     "You are a quantitative analyst. Compute and report key ratios: "
     "P/E, P/S, EV/EBITDA, ROE, ROIC, debt/equity, FCF yield. "
     "Compare to sector medians if provided. Be precise. "
     "Show formulas inline."),
    ("human",
     "Compute the requested ratios for {ticker}.\n"
     "Financials:\n{financials}"),
])

MEMO_WRITER = ChatPromptTemplate.from_messages([
    ("system",
     "You are a senior PM writing an investment memo. "
     "Use the analyst inputs below to produce a memo with sections: "
     "Thesis, Catalysts, Risks, Valuation, Recommendation (BUY/HOLD/SELL). "
     "Be decisive. Quantify everything. Cite sources by [n]."),
    ("human",
     "Question: {question}\n\n"
     "Fundamental: {fundamental}\n\n"
     "Quant: {quant}\n\n"
     "Sentiment: {sentiment}\n\n"
     "Risk: {risk}"),
])
