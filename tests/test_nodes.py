from agent.nodes import executor, planner


def test_planner_returns_only_the_plan() -> None:
    update = planner({"task": "scan for secrets", "plan": [], "results": []})
    assert list(update) == ["plan"]


def test_planner_plan_mentions_the_task() -> None:
    update = planner({"task": "scan for secrets", "plan": [], "results": []})
    assert len(update["plan"]) >= 1
    assert "scan for secrets" in update["plan"][0]


def test_executor_runs_the_first_step() -> None:
    state = {"task": "x", "plan": ["step one", "step two"], "results": []}
    assert executor(state) == {"results": ["Done: step one"]}


def test_executor_runs_the_next_unfinished_step() -> None:
    state = {
        "task": "x",
        "plan": ["step one", "step two"],
        "results": ["Done: step one"],
    }
    assert executor(state) == {"results": ["Done: step two"]}
