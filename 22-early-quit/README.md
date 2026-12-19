# Failure #22: Early Quit

> Three articles requested, one delivered, status complete.

## What it looks like in production

A user asks for three recent articles. The agent finds the first, reports success and stops. A dashboard counts it as a completed task.

## The lesson

**Code decides when the task is done.**

## Files in this folder

- `broken.py`: the bug. One of three, reported as complete.
- `fixed.py`: the fix, enforced in code.
- `tests/`: pytest cases that prove the fix holds.

## Try it yourself

```bash
python broken.py
python fixed.py
```

## The fix in one sentence

Write down what done means and let code check it.

## Read the lesson

Full written walkthrough: [Failure 22 in *The Agent Autopsy* series](https://menokoog.github.io/agent-autopsy/failures/22-early-quit/).
