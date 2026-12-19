"""List upstream case studies that changed since our last review.

Compares the commit pinned in docs/_data/upstream.json with upstream main.
It only reports. A person reads the sources and edits incidents.json.

Run: python scripts/check_upstream.py
"""
import json
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "docs" / "_data"
CASES = "docs/case-studies/"
FILE_CAP = 300  # GitHub's compare API returns at most this many files


def slug(path: str) -> str:
    return path.removeprefix(CASES).removesuffix(".md")


def classify(files: list[dict[str, str]], cited: set[str]) -> dict[str, list[str]]:
    """Split changed files into new cases and changes to cases we cite."""
    report: dict[str, list[str]] = {"new": [], "cited_changed": []}
    for item in files:
        path, status = item["filename"], item["status"]
        old = item.get("previous_filename", path)
        if old.startswith(CASES) and slug(old) in cited and status != "added":
            report["cited_changed"].append(f"{slug(old)} ({status})")
        elif status == "added" and path.startswith(CASES):
            report["new"].append(slug(path))
    return report


def main() -> None:
    pin = json.loads((DATA / "upstream.json").read_text(encoding="utf-8"))
    incidents = json.loads((DATA / "incidents.json").read_text(encoding="utf-8"))
    url = f"https://api.github.com/repos/{pin['repo']}/compare/{pin['commit']}...main"
    request = urllib.request.Request(url, headers={"User-Agent": "check-upstream"})
    with urllib.request.urlopen(request, timeout=30) as response:
        compared = json.load(response)
    files = compared.get("files", [])
    report = classify(files, {i["upstream"] for i in incidents})

    print(f"{pin['repo']}: {compared['total_commits']} commits since {pin['commit'][:7]}")
    for label, key in (("New case studies", "new"), ("Changed cases we cite", "cited_changed")):
        print(f"\n{label}: {len(report[key])}")
        for name in report[key]:
            print(f"  https://github.com/{pin['repo']}/blob/main/{CASES}{name.split()[0]}.md")
    if len(files) >= FILE_CAP:
        print(f"\nWARNING: GitHub capped the file list at {FILE_CAP}. Compare by hand.")
    if compared.get("commits"):
        print(f"\nAfter review, set commit to {compared['commits'][-1]['sha']}")


if __name__ == "__main__":
    main()
