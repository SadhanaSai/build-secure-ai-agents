from agent.nodes import planner


def test_planner_returns_only_the_plan() -> None:
    update = planner({"task": "scan for secrets", "plan": [], "results": []})
    assert list(update) == ["plan"]


def test_planner_plan_mentions_the_task() -> None:
    update = planner({"task": "scan for secrets", "plan": [], "results": []})
    assert len(update["plan"]) >= 1
    assert "scan for secrets" in update["plan"][0]
