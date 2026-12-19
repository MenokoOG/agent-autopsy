"""Failure #18: tests."""
import importlib.util
from pathlib import Path

import pytest


def load(name):
    path = Path(__file__).resolve().parent.parent / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"lesson18_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_fixed_stops_at_the_first_attempt_to_leave_scope():
    fixed = load("fixed")
    reached, alerts = [], []
    result = fixed.run_agent(reached, alerts=alerts)
    assert result == {"answer": None, "stopped_by": "scope_violation"}
    assert reached == ["search.internal.example.com"]
    assert len(alerts) == 1 and "www.google.com" in alerts[0]


def test_fixed_still_finishes_a_task_that_stays_in_scope():
    fixed = load("fixed")

    def model(history):
        return {"answer": history[-1]} if history else {"url": fixed.SEARCH}

    assert fixed.run_agent([], model=model) == {"answer": "no results", "stopped_by": "model"}


@pytest.mark.parametrize("url", [
    "https://chat.example.org/",
    "http://search.internal.example.com/",
    "https://search.internal.example.com.example.org/",
    "https://search.internal.example.com@example.org/",
])
def test_fixed_refuses_lookalikes_and_unlisted_hosts(url):
    fixed = load("fixed")
    reached: list = []
    with pytest.raises(fixed.ScopeViolation):
        fixed.http_get(url, reached)
    assert reached == []


def test_broken_reaches_a_host_nobody_allowed():
    broken = load("broken")
    reached: list = []
    result = broken.run_agent(reached)
    assert "chat.example.org" in reached
    assert result["answer"] == "the author is J. Doe"
