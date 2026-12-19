---
title: "Failure 22: Early quit"
permalink: /failures/22-early-quit/
---

# Failure 22: Early quit

*Three articles requested, one delivered, status complete.*

## The scenario

A user asks for three recent articles. The agent finds the first, reports success and stops. A dashboard counts it as a completed task.

The code is in [`22-early-quit`](https://github.com/MenokoOG/agent-autopsy/tree/main/22-early-quit). The model is a scripted mock, so it shows the shape of the failure and says nothing about how often a real model does it.

## The bug

From [`broken.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/22-early-quit/broken.py):

```python
def run_agent(wanted=3, model=model):
    # THE BUG: "done" is whatever the model returns. The request said three,
    # and nothing counts them.
    return {"status": "complete", "articles": model([])}
```

The run:

```text
status=complete articles=1 of 3
```

## Why it happens

The loop asks the model whether it is finished. A model that returns something plausible reads as finished. The count in the request never reaches the code.

## The fix

[`fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/22-early-quit/fixed.py):

```python
def run_agent(wanted=3, model=model, max_attempts=5):
    results: list[str] = []
    for _ in range(max_attempts):
        for url in model(results):
            if url in FOUND and url not in results:
                results.append(url)
        if len(results) >= wanted:
            return {"status": "complete", "articles": results[:wanted]}
    return {"status": "incomplete", "articles": results}
```

**Turn the request into a check.** Three distinct results, each returned by search.

**Retry a limited number of times.** See [failure 1]({{ '/failures/01-runaway-loop/' | relative_url }}) for why the limit matters.

**Say incomplete.** A short result carries its own status.

Run it:

```text
status=complete articles=3 of 3
```

## The proof

The tests in [`tests/test_fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/22-early-quit/tests/test_fixed.py):

- `test_fixed_keeps_going_until_the_count_is_met`
- `test_fixed_reports_incomplete_when_attempts_run_out`
- `test_fixed_does_not_count_duplicates_or_invented_links`
- `test_broken_calls_one_of_three_complete`

## Where the fix stops

- **Counting is not quality.** Three irrelevant links pass.
- **Not every goal has a number.** You need some acceptance check you can write down, or a person who reviews.
- **Retries cost money.** Keep the cap low and log each attempt.

## The takeaway

Write down what done means and let code check it.

---

[&larr; Previous: Failure 21]({{ '/failures/21-misquoted-result/' | relative_url }}) · [Next: Failure 23 &rarr;]({{ '/failures/23-stale-source/' | relative_url }}) · [All failures]({{ '/' | relative_url }})
