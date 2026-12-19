---
title: "Failure 20: Plan order"
permalink: /failures/20-plan-order/
---

# Failure 20: Plan order

*The invite went out, and then the agent checked whether anyone was free.*

## The scenario

An agent is asked to find a time for two people and send an invite. It plans two correct steps and puts them in the wrong order. The conflict shows up after the invite is in someone's inbox.

The code is in [`20-plan-order`](https://github.com/MenokoOG/agent-autopsy/tree/main/20-plan-order). The model is a scripted mock, so it shows the shape of the failure and says nothing about how often a real model does it.

## The bug

From [`broken.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/20-plan-order/broken.py):

```python
def run_agent(task, world, model=model):
    # THE BUG: the plan runs as written. Nothing knows that one step depends
    # on another, so the mistake is found after it has happened.
    for step in model(task):
        run_step(step, world)
    return {"status": "done"}
```

The run:

```text
{'status': 'done'}
invites sent before anyone checked: ['Tue 10:00']
```

## Why it happens

A model writes a plan as text. Nothing in that text enforces that one step needs the result of another. An executor that runs steps one by one finds the mistake only after the side effect.

## The fix

[`fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/20-plan-order/fixed.py):

```python
def plan_problem(plan):
    done: set[str] = set()
    for step in plan:
        if step not in REQUIRES:
            return f"unknown step: {step}"
        missing = REQUIRES[step] - done
        if missing:
            return f"{step} needs {', '.join(sorted(missing))} first"
        done.add(step)
    return None
```

**Declare what each step needs.** `REQUIRES` is data the code owns.

**Validate the whole plan first.** A rejected plan has run nothing.

**Reject unknown steps.** A step with no declared requirements is not safe to run.

Run it:

```text
{'status': 'rejected_plan', 'reason': 'send_invite needs check_calendar first'}
invites sent: []
```

## The proof

The tests in [`tests/test_fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/20-plan-order/tests/test_fixed.py):

- `test_fixed_rejects_a_bad_order_with_no_side_effects`
- `test_fixed_runs_a_correct_plan`
- `test_fixed_rejects_an_unknown_step_before_running_anything`
- `test_broken_sends_before_checking`

## Where the fix stops

- **Order is not success.** A calendar check that finds a conflict must still stop the invite. Pass the result forward and check it.
- **The rules are only as good as the list.** A new tool needs its requirements declared.
- **Parallel steps need more than this.** Two branches can each be valid and still collide.

## The takeaway

Check the whole plan against declared dependencies before the first step runs.

---

[&larr; Previous: Failure 19]({{ '/failures/19-goal-misinterpretation/' | relative_url }}) · [Next: Failure 21 &rarr;]({{ '/failures/21-misquoted-result/' | relative_url }}) · [All failures]({{ '/' | relative_url }})
