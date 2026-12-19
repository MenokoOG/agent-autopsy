"""Failure #22: Early Quit (BROKEN).

The user asked for three articles. The agent found one, said it was done, and
the code believed it.

Run: python broken.py
"""
FOUND = ["https://example.com/a", "https://example.com/b", "https://example.com/c"]


def model(results):
    """Mock model that stops after the first hit, then adds one each time it
    is asked again."""
    return FOUND[: len(results) + 1]


def run_agent(wanted=3, model=model):
    # THE BUG: "done" is whatever the model returns. The request said three,
    # and nothing counts them.
    return {"status": "complete", "articles": model([])}


if __name__ == "__main__":
    result = run_agent()
    print(f"status={result['status']} articles={len(result['articles'])} of 3")
