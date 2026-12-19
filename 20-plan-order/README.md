# Failure #20: Plan Order

> The invite went out, and then the agent checked whether anyone was free.

## What it looks like in production

An agent is asked to find a time for two people and send an invite. It plans two correct steps and puts them in the wrong order. The conflict shows up after the invite is in someone's inbox.

## The lesson

**Validate the plan before running any of it.**

## Files in this folder

- `broken.py`: the bug. The steps were right and the order was wrong.
- `fixed.py`: the fix, enforced in code.
- `tests/`: pytest cases that prove the fix holds.

## Try it yourself

```bash
python broken.py
python fixed.py
```

## The fix in one sentence

Check the whole plan against declared dependencies before the first step runs.

## Read the lesson

Full written walkthrough: [Failure 20 in *The Agent Autopsy* series](https://menokoog.github.io/agent-autopsy/failures/20-plan-order/).
