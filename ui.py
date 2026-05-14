
import streamlit as st
from app.graph.strategist import strategist

st.set_page_config(page_title="FinSight AI", page_icon="")
st.title(" FinSight AI")
st.subheader("Equity Research Assistant")

ticker = st.text_input("Enter Ticker Symbol", "NVDA")
question = st.text_area("Your Question", "Should we initiate a position?")

if st.button("Generate Investment Memo", type="primary"):
    with st.spinner("Analyzing... please wait"):
        memo = strategist.invoke({
            "ticker": ticker.upper(),
            "question": question,
            "messages": [], "fundamental": None,
            "quant": None, "sentiment": None,
            "risk": None, "memo": None, "next": "",
        }, config={"configurable": {"thread_id": f"{ticker}-1"}})

        m = memo["memo"]

        # Metrics row
        col1, col2, col3 = st.columns(3)
        col1.metric("Rating", m.rating)
        col2.metric("Target Price", f"${m.target_price}")
        col3.metric("Confidence", f"{m.confidence*100:.0f}%")

        st.divider()

        st.subheader(" Thesis")
        st.write(m.thesis)

        st.subheader(" Catalysts")
        for c in m.catalysts:
            st.success(f"{c}")

        st.subheader(" Risks")
        for r in m.risks:
            st.warning(f"{r}")

        st.subheader(" Valuation")
        st.info(m.valuation_summary)
