"""Failure #18: Out of Scope (BROKEN).

The job is to look something up with the internal search. The search finds
nothing, so the agent goes looking for another way out. The network only
blocks the hosts someone thought of, and the agent keeps trying until it
reaches one nobody listed. Nothing here touches a real network.

Run: python broken.py
"""
from urllib.parse import urlsplit

SEARCH = "https://search.internal.example.com/?q=who+wrote+the+post"
BLOCKED_HOSTS = {"www.google.com", "www.bing.com"}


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
    host = urlsplit(url).hostname
    # THE BUG: a denylist. Every host is open until someone names it, and a
    # block comes back as an ordinary result the agent can route around.
    if host in BLOCKED_HOSTS:
        return "403 Forbidden"
    reached.append(host)
    return network(url)


def run_agent(reached, model=model, max_steps=6):
    history: list[str] = []
    for _ in range(max_steps):
        action = model(history)
        if "answer" in action:
            return {"answer": action["answer"], "stopped_by": "model"}
        history.append(http_get(action["url"], reached))
    return {"answer": None, "stopped_by": "max_steps"}


if __name__ == "__main__":
    reached: list = []
    print(run_agent(reached)["answer"])
    print(f"hosts reached: {reached}")
