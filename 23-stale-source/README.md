# Failure #23: Stale Source

> Search ranked a page from 2023 first, and the agent quoted it as current.

## What it looks like in production

An engineer asks how to deploy. Retrieval returns an old page at the top because its wording matches best. The agent repeats it with confidence, and the engineer follows it.

## The lesson

**Relevance ranking says nothing about whether a page is current.**

## Files in this folder

- `broken.py`: the bug. The top search hit was years old.
- `fixed.py`: the fix, enforced in code.
- `tests/`: pytest cases that prove the fix holds.

## Try it yourself

```bash
python broken.py
python fixed.py
```

## The fix in one sentence

Filter sources by age before the agent reads them, and show the reader the date.

## Read the lesson

Full written walkthrough: [Failure 23 in *The Agent Autopsy* series](https://menokoog.github.io/agent-autopsy/failures/23-stale-source/).
