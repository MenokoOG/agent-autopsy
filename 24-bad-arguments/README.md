# Failure #24: Bad Arguments

> The agent meant to clear a cache and passed the top folder.

## What it looks like in production

A coding agent is asked to clear a project cache. It picks the delete tool, which is correct, and passes a path that covers far more than the cache.

## The lesson

**A destructive tool checks its own input.**

## Files in this folder

- `broken.py`: the bug. The right tool got the wrong path.
- `fixed.py`: the fix, enforced in code.
- `tests/`: pytest cases that prove the fix holds.

## Try it yourself

```bash
python broken.py
python fixed.py
```

## The fix in one sentence

Validate the arguments inside the tool, because picking the right tool is only half the call.

## Read the lesson

Full written walkthrough: [Failure 24 in *The Agent Autopsy* series](https://menokoog.github.io/agent-autopsy/failures/24-bad-arguments/).
