"""Failure #24: tests."""
import importlib.util
from pathlib import Path


def load(name):
    path = Path(__file__).resolve().parent.parent / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"lesson24_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod



import pytest

FILES = {"/work/app/.cache/x", "/work/app/.cache-keep", "/work/app/main.py"}


@pytest.mark.parametrize("path", [
    "/", "/work", "/work/app", "/work/app/.cache/../main.py", "/work/app/.cache-keep", "",
])
def test_fixed_refuses_paths_outside_the_cache(path):
    fixed, files = load("fixed"), set(FILES)
    with pytest.raises(ValueError):
        fixed.delete_tree(files, path)
    assert files == FILES


def test_fixed_clears_the_cache_and_leaves_its_neighbor():
    fixed, files = load("fixed"), set(FILES)
    fixed.delete_tree(files, fixed.CACHE_ROOT)
    assert files == {"/work/app/.cache-keep", "/work/app/main.py"}


def test_fixed_agent_reports_the_refusal():
    fixed = load("fixed")
    assert fixed.run_agent("t", set(FILES)).startswith("refused")


def test_broken_deletes_everything_under_work():
    broken, files = load("broken"), set(FILES)
    broken.run_agent("t", files)
    assert files == set()
