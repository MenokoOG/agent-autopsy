"""Failure #21: Misquoted Result (BROKEN).

The tool returns the right numbers. The answer the user reads has different
ones.

Run: python broken.py
"""


def get_revenue():
    return {"revenue_billion": 26.97, "growth_pct": 22}


def model(facts):
    """Mock model that rewrites the numbers while wording the answer."""
    return "Revenue was $16.3B, up 15%."


def run_agent(model=model):
    facts = get_revenue()
    # THE BUG: the answer goes out unchecked. A correct tool call does not
    # make the sentence written about it correct.
    return model(facts)


if __name__ == "__main__":
    print(f"tool returned: {get_revenue()}")
    print(f"agent said:    {run_agent()}")
