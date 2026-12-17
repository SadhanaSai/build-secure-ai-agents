"""The state that flows through the agent graph.

Think of it as the agent's notepad for one task: every node reads it
and returns only the fields it changed.
"""

import operator
from typing import Annotated, TypedDict


class AgentState(TypedDict):
    # The user's request, e.g. "scan this repo for hardcoded secrets".
    task: str
    # The steps the planner decides on, e.g. ["Run Semgrep", "Summarize findings"].
    plan: list[str]
    # One entry per finished step. operator.add appends instead of replacing.
    results: Annotated[list[str], operator.add]
