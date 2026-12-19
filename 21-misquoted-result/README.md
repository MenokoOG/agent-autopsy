# Failure #21: Misquoted Result

> The tool returned 26.97, and the agent reported 16.3.

## What it looks like in production

A finance agent calls a tool and gets the correct figures. The sentence it writes for the user carries different ones. The logs show a successful tool call, so nothing looks wrong.

## The lesson

**Check the final sentence against the tool result.**

## Files in this folder

- `broken.py`: the bug. The tool was right and the answer was wrong.
- `fixed.py`: the fix, enforced in code.
- `tests/`: pytest cases that prove the fix holds.

## Try it yourself

```bash
python broken.py
python fixed.py
```

## The fix in one sentence

A correct tool call does not make the answer correct, so check the answer against the result.

## Read the lesson

Full written walkthrough: [Failure 21 in *The Agent Autopsy* series](https://menokoog.github.io/agent-autopsy/failures/21-misquoted-result/).
