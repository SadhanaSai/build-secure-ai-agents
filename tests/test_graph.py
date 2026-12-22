from langgraph.graph import END

from agent.graph import build_graph, next_step


def test_router_sends_to_executor_while_steps_remain() -> None:
    state = {"task": "x", "plan": ["a", "b"], "results": ["Done: a"]}
    assert next_step(state) == "executor"


def test_router_ends_when_every_step_is_done() -> None:
    state = {"task": "x", "plan": ["a", "b"], "results": ["Done: a", "Done: b"]}
    assert next_step(state) == END


def test_router_ends_on_an_empty_plan() -> None:
    assert next_step({"task": "x", "plan": [], "results": []}) == END


def test_agent_runs_every_step_exactly_once() -> None:
    final = build_graph().invoke({"task": "scan", "plan": [], "results": []})
    assert len(final["results"]) == len(final["plan"]) == 2
