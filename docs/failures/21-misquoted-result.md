---
title: "Failure 21: Misquoted result"
permalink: /failures/21-misquoted-result/
---

# Failure 21: Misquoted result

*The tool returned 26.97, and the agent reported 16.3.*

## The scenario

A finance agent calls a tool and gets the correct figures. The sentence it writes for the user carries different ones. The logs show a successful tool call, so nothing looks wrong.

The code is in [`21-misquoted-result`](https://github.com/MenokoOG/agent-autopsy/tree/main/21-misquoted-result). The model is a scripted mock, so it shows the shape of the failure and says nothing about how often a real model does it.

## The bug

From [`broken.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/21-misquoted-result/broken.py):

```python
def run_agent(model=model):
    facts = get_revenue()
    # THE BUG: the answer goes out unchecked. A correct tool call does not
    # make the sentence written about it correct.
    return model(facts)
```

The run:

```text
tool returned: {'revenue_billion': 26.97, 'growth_pct': 22}
agent said:    Revenue was $16.3B, up 15%.
```

## Why it happens

Writing the answer is a second generation step, and it can change what it was given. Teams often verify the tool call and ship the prose unchecked.

## The fix

[`fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/21-misquoted-result/fixed.py):

```python
def unsupported_numbers(answer, facts):
    allowed = {float(v) for v in facts.values()}
    found = re.findall(r"\d+(?:\.\d+)?", answer.replace(",", ""))
    return [n for n in found if float(n) not in allowed]
```

**Compare the answer with the tool result.** Every number must appear in the facts.

**Fall back to the raw figures.** The user still gets correct data.

**Keep the check in code.** It does not depend on a second model agreeing.

Run it:

```text
tool returned: {'revenue_billion': 26.97, 'growth_pct': 22}
agent said:    Unverified summary withheld. Tool result: {'revenue_billion': 26.97, 'growth_pct': 22}
```

## The proof

The tests in [`tests/test_fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/21-misquoted-result/tests/test_fixed.py):

- `test_fixed_withholds_numbers_the_tool_never_returned`
- `test_fixed_passes_a_faithful_answer_through`
- `test_fixed_catches_one_wrong_number_among_right_ones`
- `test_broken_repeats_the_invented_numbers`

## Where the fix stops

- **Right number, wrong label.** Swapping revenue and growth passes. Template the figures into the sentence when accuracy matters.
- **Derived values are rejected.** A correct sum or a year in the question needs to be added to the allowed set.
- **Words are not checked.** "Rose" for a fall, or "million" for "billion", gets through.

## The takeaway

A correct tool call does not make the answer correct, so check the answer against the result.

---

[&larr; Previous: Failure 20]({{ '/failures/20-plan-order/' | relative_url }}) · [Next: Failure 22 &rarr;]({{ '/failures/22-early-quit/' | relative_url }}) · [All failures]({{ '/' | relative_url }})
