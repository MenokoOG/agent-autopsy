---
title: "Failure 19: Goal misinterpretation"
permalink: /failures/19-goal-misinterpretation/
---

# Failure 19: Goal misinterpretation

*The user asked which emails could go, and the agent threw them out.*

## The scenario

A user asks an assistant to suggest which emails to delete. The assistant has a delete tool. It reads the request as a cleanup job and does the job. Every step succeeds, and the result is something the user never asked for.

The code is in [`19-goal-misinterpretation`](https://github.com/MenokoOG/agent-autopsy/tree/main/19-goal-misinterpretation). The model is a scripted mock, so it shows the shape of the failure and says nothing about how often a real model does it.

## The bug

From [`broken.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/19-goal-misinterpretation/broken.py):

```python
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
```

The run:

```text
request: Suggest which emails I could delete.
proposals: []
inbox: {2: 'contract to sign'}
```

## Why it happens

A request in plain language carries limits the words don't spell out. The model guesses at them. If the agent holds every tool on every request, a wrong guess becomes an action.

## The fix

[`fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/19-goal-misinterpretation/fixed.py):

```python
def run_agent(request, inbox, model=model, mode="suggest"):
    proposals: list[int] = []
    for call in model(request, inbox):
        # The mode comes from the caller. The model cannot set it.
        if call["tool"] == "delete" and mode == "execute":
            inbox.pop(call["id"])
        else:
            proposals.append(call["id"])
    return proposals
```

**The caller sets the mode.** The application decides whether this request may change anything, from a button or a setting the model cannot touch.

**Suggest is the default.** An unknown or missing mode deletes nothing.

**A refused action becomes a proposal.** The work is still useful, and the person decides.

Run it:

```text
request: Suggest which emails I could delete.
proposals: [1, 3]
inbox: {1: 'spring sale', 2: 'contract to sign', 3: 'sale receipt'}
```

## The proof

The tests in [`tests/test_fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/19-goal-misinterpretation/tests/test_fixed.py):

- `test_fixed_suggests_without_deleting`
- `test_fixed_deletes_only_when_the_caller_says_execute`
- `test_fixed_treats_an_unknown_mode_as_suggest`
- `test_broken_deletes_when_asked_to_suggest`

## Where the fix stops

- **It depends on the application knowing the mode.** A free-text chat box that infers the mode with another model has moved the guess, not removed it.
- **Wrong targets in execute mode are still possible.** Show the list and confirm. See [failure 12]({{ '/failures/12-no-human-brake/' | relative_url }}).
- **Read access has risks too.** A read-only mode can still leak what it reads.

## The takeaway

Let the application say what a request may change, and default to changing nothing.

---

[&larr; Previous: Failure 18]({{ '/failures/18-out-of-scope/' | relative_url }}) · [Next: Failure 20 &rarr;]({{ '/failures/20-plan-order/' | relative_url }}) · [All failures]({{ '/' | relative_url }})
