"""The agent graph: planner -> executor (once per step) -> end.

Try it:  .venv/bin/python -m agent.graph "scan this repo for hardcoded secrets"
"""

import sys

from langgraph.graph import END, START, StateGraph

from agent.nodes import executor, planner
from agent.state import AgentState


def next_step(state: AgentState) -> str:
    """Router: go to the executor while plan steps remain, otherwise finish."""
    if len(state["results"]) < len(state["plan"]):
        return "executor"
    return END


def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("planner", planner)
    graph.add_node("executor", executor)

    graph.add_edge(START, "planner")
    graph.add_conditional_edges("planner", next_step, ["executor", END])
    graph.add_conditional_edges("executor", next_step, ["executor", END])
    return graph.compile()


if __name__ == "__main__":
    task = " ".join(sys.argv[1:]) or "scan this repo for hardcoded secrets"
    final = build_graph().invoke({"task": task, "plan": [], "results": []})
    for line in final["results"]:
        print(line)
