"""Failure #23: Stale Source (BROKEN).

Search ranks an old wiki page first. The agent quotes it as current advice.

Run: python broken.py
"""
from datetime import date

DOCS = [
    {"text": "Deploy by copying files to the server.", "updated": date(2023, 1, 9)},
    {"text": "Deploy through the pipeline only.", "updated": date(2026, 11, 2)},
]


def search(query):
    return DOCS


def run_agent(question):
    # THE BUG: the top hit is treated as true. Ranking measures how well the
    # text matches the question, and says nothing about whether it is current.
    return search(question)[0]["text"]


if __name__ == "__main__":
    print(run_agent("How do I deploy?"))
