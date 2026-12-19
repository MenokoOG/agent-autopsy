"""Failure #23: tests."""
import importlib.util
from pathlib import Path


def load(name):
    path = Path(__file__).resolve().parent.parent / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"lesson23_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod



from datetime import date

TODAY = date(2026, 12, 19)


def test_fixed_skips_the_old_top_hit_and_shows_the_date():
    fixed = load("fixed")
    result = fixed.run_agent("deploy", TODAY)
    assert result == "Deploy through the pipeline only. (source updated 2026-11-02)"


def test_fixed_says_so_when_nothing_is_current():
    fixed = load("fixed")
    result = fixed.run_agent("deploy", date(2029, 1, 1))
    assert result.startswith("No current source")


def test_fixed_ignores_an_undated_document():
    fixed = load("fixed")
    result = fixed.run_agent("deploy", TODAY, find=lambda q: [{"text": "Trust me."}])
    assert result.startswith("No current source")


def test_broken_quotes_the_old_page():
    broken = load("broken")
    assert broken.run_agent("deploy").startswith("Deploy by copying")
