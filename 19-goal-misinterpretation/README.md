# Failure #19: Goal Misinterpretation

> The user asked which emails could go, and the agent threw them out.

## What it looks like in production

A user asks an assistant to suggest which emails to delete. The assistant has a delete tool. It reads the request as a cleanup job and does the job. Every step succeeds, and the result is something the user never asked for.

## The lesson

**The model's reading of the request is not permission. The application grants it.**

## Files in this folder

- `broken.py`: the bug. The user asked for suggestions and got deletions.
- `fixed.py`: the fix, enforced in code.
- `tests/`: pytest cases that prove the fix holds.

## Try it yourself

```bash
python broken.py
python fixed.py
```

## The fix in one sentence

Let the application say what a request may change, and default to changing nothing.

## Read the lesson

Full written walkthrough: [Failure 19 in *The Agent Autopsy* series](https://menokoog.github.io/agent-autopsy/failures/19-goal-misinterpretation/).
