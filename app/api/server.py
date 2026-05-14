from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from langserve import add_routes
from app.graph.strategist import strategist
from app.core.schemas import InvestmentMemo

app = FastAPI(title="FinSight AI", version="0.3.0")

class MemoRequest(BaseModel):
    ticker: str
    question: str
    session_id: str = "default"

@app.post("/api/v1/memo", response_model=InvestmentMemo)
def generate_memo(req: MemoRequest):
    config = {"configurable": {"thread_id": req.session_id}}
    try:
        result = strategist.invoke({
            "ticker": req.ticker.upper(),
            "question": req.question,
            "messages": [], "fundamental": None, "quant": None,
            "sentiment": None, "risk": None, "memo": None, "next": "",
        }, config=config)
        if not result.get("memo"):
            raise HTTPException(500, "Memo generation failed")
        return result["memo"]
    except Exception as e:
        raise HTTPException(500, str(e))

@app.get("/health")
def health():
    return {"status": "ok"}

# LangServe routes (gives you /strategist/invoke, /strategist/stream, playground)
add_routes(app, strategist, path="/strategist")


__init__.py