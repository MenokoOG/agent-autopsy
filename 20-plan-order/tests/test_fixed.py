"""Failure #20: tests."""
import importlib.util
from pathlib import Path


def load(name):
    path = Path(__file__).resolve().parent.parent / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"lesson20_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod



def world():
    return {"sent": [], "checked": False}


def test_fixed_rejects_a_bad_order_with_no_side_effects():
    fixed, state = load("fixed"), world()
    result = fixed.run_agent("t", state)
    assert result["status"] == "rejected_plan"
    assert state == world()


def test_fixed_runs_a_correct_plan():
    fixed, state = load("fixed"), world()
    result = fixed.run_agent("t", state, model=lambda t: ["check_calendar", "send_invite"])
    assert result == {"status": "done"}
    assert state["sent"] == ["Tue 10:00"]


def test_fixed_rejects_an_unknown_step_before_running_anything():
    fixed, state = load("fixed"), world()
    result = fixed.run_agent("t", state, model=lambda t: ["check_calendar", "book_room"])
    assert "unknown step" in result["reason"]
    assert state == world()


def test_broken_sends_before_checking():
    broken, state = load("broken"), world()
    broken.run_step("send_invite", state)
    assert state["sent"] and not state["checked"]
    assert broken.run_agent("t", world()) == {"status": "done"}
