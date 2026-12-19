"""Failure #19: Goal Misinterpretation (BROKEN).

The user asked for suggestions. The model read the request as permission to
act, and the agent had a delete tool in its hand.

Run: python broken.py
"""
REQUEST = "Suggest which emails I could delete."


def model(request, inbox):
    """Mock model that hears "clean up my inbox" and does it."""
    return [{"tool": "delete", "id": i} for i, subject in inbox.items() if "sale" in subject]


def run_agent(request, inbox, model=model):
    proposals: list[int] = []
    for call in model(request, inbox):
        # THE BUG: every tool the model names is available, whatever the
        # user asked for. The model's reading of the goal is the permission.
        if call["tool"] == "delete":
            inbox.pop(call["id"])
        else:
            proposals.append(call["id"])
    return proposals


if __name__ == "__main__":
    inbox = {1: "spring sale", 2: "contract to sign", 3: "sale receipt"}
    print(f"request: {REQUEST}")
    print(f"proposals: {run_agent(REQUEST, inbox)}")
    print(f"inbox: {inbox}")
