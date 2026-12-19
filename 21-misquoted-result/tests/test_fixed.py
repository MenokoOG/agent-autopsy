"""Failure #21: tests."""
import importlib.util
from pathlib import Path


def load(name):
    path = Path(__file__).resolve().parent.parent / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"lesson21_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod



def test_fixed_withholds_numbers_the_tool_never_returned():
    fixed = load("fixed")
    result = fixed.run_agent()
    assert "16.3" not in result
    assert "26.97" in result


def test_fixed_passes_a_faithful_answer_through():
    fixed = load("fixed")
    answer = "Revenue was $26.97B, up 22%."
    assert fixed.run_agent(model=lambda facts: answer) == answer


def test_fixed_catches_one_wrong_number_among_right_ones():
    fixed = load("fixed")
    assert fixed.unsupported_numbers("$26.97B, up 23%", fixed.get_revenue()) == ["23"]


def test_broken_repeats_the_invented_numbers():
    broken = load("broken")
    assert "16.3" in broken.run_agent()
