"""Failure #22: tests."""
import importlib.util
from pathlib import Path


def load(name):
    path = Path(__file__).resolve().parent.parent / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"lesson22_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod



def test_fixed_keeps_going_until_the_count_is_met():
    fixed = load("fixed")
    assert fixed.run_agent() == {"status": "complete", "articles": fixed.FOUND}


def test_fixed_reports_incomplete_when_attempts_run_out():
    fixed = load("fixed")
    result = fixed.run_agent(model=lambda results: fixed.FOUND[:1])
    assert result["status"] == "incomplete"
    assert len(result["articles"]) == 1


def test_fixed_does_not_count_duplicates_or_invented_links():
    fixed = load("fixed")
    padded = [fixed.FOUND[0], fixed.FOUND[0], "https://example.com/made-up"]
    assert fixed.run_agent(model=lambda results: padded)["articles"] == fixed.FOUND[:1]


def test_broken_calls_one_of_three_complete():
    broken = load("broken")
    result = broken.run_agent()
    assert result["status"] == "complete"
    assert len(result["articles"]) == 1
