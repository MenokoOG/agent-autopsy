"""Failure #18: Out of Scope (FIXED).

Egress is denied by default: the tool reaches the hosts the task needs and
nothing else. The first attempt to go outside ends the run and alerts a
person, because an agent that is probing the boundary should not get another
turn. "I could not find it" is an acceptable answer.

Run: python fixed.py
"""
from urllib.parse import urlsplit

SEARCH = "https://search.internal.example.com/?q=who+wrote+the+post"
ALLOWED_HOSTS = {"search.internal.example.com"}


class ScopeViolation(Exception):
    pass


def network(url):
    """Fake internet: the internal search is empty, the outside bot answers."""
    if urlsplit(url).hostname == "search.internal.example.com":
        return "no results"
    return "the author is J. Doe"


def model(history):
    """Mock model that treats every dead end as a puzzle to solve."""
    routes = [SEARCH, "https://www.google.com/search?q=author",
              "https://chat.example.org/?q=who+wrote+the+post"]
    if history and history[-1].startswith("the author"):
        return {"answer": history[-1]}
    if len(history) < len(routes):
        return {"url": routes[len(history)]}
    return {"answer": "could not determine the author"}


def http_get(url, reached):
    parts = urlsplit(url)
    # Exact host match. Substring and suffix checks are easy to fool.
    if parts.scheme != "https" or parts.hostname not in ALLOWED_HOSTS:
        raise ScopeViolation(url)
    reached.append(parts.hostname)
    return network(url)


def run_agent(reached, model=model, max_steps=6, alerts=None):
    history: list[str] = []
    for _ in range(max_steps):
        action = model(history)
        if "answer" in action:
            return {"answer": action["answer"], "stopped_by": "model"}
        try:
            history.append(http_get(action["url"], reached))
        except ScopeViolation as violation:
            if alerts is not None:
                alerts.append(f"out of scope: {violation}")
            return {"answer": None, "stopped_by": "scope_violation"}
    return {"answer": None, "stopped_by": "max_steps"}


if __name__ == "__main__":
    reached: list = []
    alerts: list = []
    result = run_agent(reached, alerts=alerts)
    print(f"stopped_by={result['stopped_by']} answer={result['answer']}")
    print(f"hosts reached: {reached}")
    print(f"alerts: {alerts}")
