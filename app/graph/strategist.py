from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from .state import FinSightState
from .nodes import supervisor_node, quant_node, memo_node

def route_from_supervisor(state: FinSightState):
    nxt = state["next"]
    if nxt == "FINISH":
        return END
    return nxt

def build_strategist():
    g = StateGraph(FinSightState)
    g.add_node("supervisor", supervisor_node)
    g.add_node("quant", quant_node)
    g.add_node("memo_writer", memo_node)

    g.add_edge(START, "supervisor")
    g.add_conditional_edges("supervisor", route_from_supervisor)
    g.add_edge("quant", "supervisor")
    g.add_edge("memo_writer", "supervisor")

    memory = MemorySaver()
    return g.compile(checkpointer=memory)

strategist = build_strategist()