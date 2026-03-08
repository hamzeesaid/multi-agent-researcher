from typing import TypedDict, List, Annotated
from langgraph.graph import StateGraph, END
import operator

from agents.orchestrator import orchestrate
from agents.searcher import search
from agents.analyst import analyze
from agents.critic import critique
from agents.reporter import generate_report


class ResearchState(TypedDict):
    query: str
    sub_tasks: List[str]
    search_results: Annotated[List[dict], operator.add]
    analysis: str
    critique: str
    report: str
    iteration: int
    status: str


def should_revise(state: ResearchState) -> str:
    if state["iteration"] < 2 and "needs_revision" in state.get("critique", ""):
        return "revise"
    return "report"


def build_graph() -> StateGraph:
    workflow = StateGraph(ResearchState)

    workflow.add_node("orchestrate", orchestrate)
    workflow.add_node("search", search)
    workflow.add_node("analyze", analyze)
    workflow.add_node("critique", critique)
    workflow.add_node("report", generate_report)

    workflow.set_entry_point("orchestrate")
    workflow.add_edge("orchestrate", "search")
    workflow.add_edge("search", "analyze")
    workflow.add_edge("analyze", "critique")
    workflow.add_conditional_edges("critique", should_revise, {"revise": "analyze", "report": "report"})
    workflow.add_edge("report", END)

    return workflow.compile()


research_graph = build_graph()
