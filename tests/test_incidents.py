"""Tests for the incident data and the upstream check."""
import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INCIDENTS = json.loads((ROOT / "docs/_data/incidents.json").read_text(encoding="utf-8"))
FIELDS = {"id", "failure", "title", "date", "kind", "summary", "source_name", "source", "upstream"}


def load_checker():
    spec = importlib.util.spec_from_file_location("check_upstream", ROOT / "scripts/check_upstream.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_every_incident_has_every_field():
    for item in INCIDENTS:
        assert set(item) == FIELDS, item.get("id")
        assert all(item.values()), item["id"]


def test_incident_ids_are_unique():
    ids = [i["id"] for i in INCIDENTS]
    assert len(ids) == len(set(ids))


def test_every_incident_points_at_a_real_failure_and_an_https_source():
    index = (ROOT / "docs/_data/failures.yml").read_text(encoding="utf-8")
    numbers = set(re.findall(r'num: "(\d+)"', index))
    for item in INCIDENTS:
        assert item["failure"] in numbers, item["id"]
        assert item["source"].startswith("https://"), item["id"]


def test_checker_separates_new_cases_from_changes_to_cited_ones():
    checker = load_checker()
    files = [
        {"filename": "docs/case-studies/brand-new.md", "status": "added"},
        {"filename": "docs/case-studies/cited.md", "status": "modified"},
        {"filename": "docs/case-studies/ignored.md", "status": "modified"},
        {"filename": "README.md", "status": "modified"},
    ]
    assert checker.classify(files, {"cited"}) == {
        "new": ["brand-new"],
        "cited_changed": ["cited (modified)"],
    }


def test_checker_flags_a_cited_case_that_was_renamed_or_removed():
    checker = load_checker()
    files = [
        {"filename": "docs/case-studies/b.md", "previous_filename": "docs/case-studies/a.md", "status": "renamed"},
        {"filename": "docs/case-studies/gone.md", "status": "removed"},
    ]
    report = checker.classify(files, {"a", "gone"})
    assert report["cited_changed"] == ["a (renamed)", "gone (removed)"]
