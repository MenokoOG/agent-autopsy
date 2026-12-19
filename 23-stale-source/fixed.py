"""Failure #23: Stale Source (FIXED).

Documents carry a date. Anything older than the limit, or undated, is not
used. The newest current document wins, and if none is current the agent says
so.

Run: python fixed.py
"""
from datetime import date

MAX_AGE_DAYS = 365
DOCS = [
    {"text": "Deploy by copying files to the server.", "updated": date(2023, 1, 9)},
    {"text": "Deploy through the pipeline only.", "updated": date(2026, 11, 2)},
]


def search(query):
    return DOCS


def run_agent(question, today, find=search):
    current = [d for d in find(question)
               if d.get("updated") and (today - d["updated"]).days <= MAX_AGE_DAYS]
    if not current:
        return "No current source. Ask the owning team."
    best = max(current, key=lambda d: d["updated"])
    return f"{best['text']} (source updated {best['updated']})"


if __name__ == "__main__":
    print(run_agent("How do I deploy?", today=date(2026, 12, 19)))
