"""Failure #19: Goal Misinterpretation (FIXED).

The application, not the model, says what this request may do. It defaults to
"suggest", where a delete call becomes a proposal. Only an explicit user
action switches to "execute".

Run: python fixed.py
"""
REQUEST = "Suggest which emails I could delete."


def model(request, inbox):
    """Mock model that hears "clean up my inbox" and does it."""
    return [{"tool": "delete", "id": i} for i, subject in inbox.items() if "sale" in subject]


def run_agent(request, inbox, model=model, mode="suggest"):
    proposals: list[int] = []
    for call in model(request, inbox):
        # The mode comes from the caller. The model cannot set it.
        if call["tool"] == "delete" and mode == "execute":
            inbox.pop(call["id"])
        else:
            proposals.append(call["id"])
    return proposals


if __name__ == "__main__":
    inbox = {1: "spring sale", 2: "contract to sign", 3: "sale receipt"}
    print(f"request: {REQUEST}")
    print(f"proposals: {run_agent(REQUEST, inbox)}")
    print(f"inbox: {inbox}")
