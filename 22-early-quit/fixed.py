"""Failure #22: Early Quit (FIXED).

Code decides when the task is done: enough distinct results, each one really
returned by search. Short runs are retried a limited number of times and then
reported as incomplete.

Run: python fixed.py
"""
FOUND = ["https://example.com/a", "https://example.com/b", "https://example.com/c"]


def model(results):
    """Mock model that stops after the first hit, then adds one each time it
    is asked again."""
    return FOUND[: len(results) + 1]


def run_agent(wanted=3, model=model, max_attempts=5):
    results: list[str] = []
    for _ in range(max_attempts):
        for url in model(results):
            if url in FOUND and url not in results:
                results.append(url)
        if len(results) >= wanted:
            return {"status": "complete", "articles": results[:wanted]}
    return {"status": "incomplete", "articles": results}


if __name__ == "__main__":
    result = run_agent()
    print(f"status={result['status']} articles={len(result['articles'])} of 3")
