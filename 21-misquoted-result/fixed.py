"""Failure #21: Misquoted Result (FIXED).

Every number in the answer must appear in the tool result. If one doesn't,
the user gets the raw figures instead of the sentence.

Run: python fixed.py
"""
import re


def get_revenue():
    return {"revenue_billion": 26.97, "growth_pct": 22}


def model(facts):
    """Mock model that rewrites the numbers while wording the answer."""
    return "Revenue was $16.3B, up 15%."


def unsupported_numbers(answer, facts):
    allowed = {float(v) for v in facts.values()}
    found = re.findall(r"\d+(?:\.\d+)?", answer.replace(",", ""))
    return [n for n in found if float(n) not in allowed]


def run_agent(model=model):
    facts = get_revenue()
    answer = model(facts)
    if unsupported_numbers(answer, facts):
        return f"Unverified summary withheld. Tool result: {facts}"
    return answer


if __name__ == "__main__":
    print(f"tool returned: {get_revenue()}")
    print(f"agent said:    {run_agent()}")
