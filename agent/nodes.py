"""Graph nodes. Each takes the state and returns only the fields it changed."""

from agent.state import AgentState


def planner(state: AgentState) -> dict[str, list[str]]:
    """Break the task into steps. Placeholder: returns a fixed plan for now."""
    return {"plan": [f"Analyze the request: {state['task']}", "Summarize the findings"]}
