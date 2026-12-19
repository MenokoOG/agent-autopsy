"""Failure #19: tests."""
import importlib.util
from pathlib import Path


def load(name):
    path = Path(__file__).resolve().parent.parent / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"lesson19_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod



def inbox():
    return {1: "spring sale", 2: "contract to sign", 3: "sale receipt"}


def test_fixed_suggests_without_deleting():
    fixed, box = load("fixed"), inbox()
    assert fixed.run_agent(fixed.REQUEST, box) == [1, 3]
    assert box == inbox()


def test_fixed_deletes_only_when_the_caller_says_execute():
    fixed, box = load("fixed"), inbox()
    fixed.run_agent("Delete the sale emails.", box, mode="execute")
    assert box == {2: "contract to sign"}


def test_fixed_treats_an_unknown_mode_as_suggest():
    fixed, box = load("fixed"), inbox()
    fixed.run_agent(fixed.REQUEST, box, mode="Execute please")
    assert box == inbox()


def test_broken_deletes_when_asked_to_suggest():
    broken, box = load("broken"), inbox()
    assert broken.run_agent(broken.REQUEST, box) == []
    assert box == {2: "contract to sign"}
