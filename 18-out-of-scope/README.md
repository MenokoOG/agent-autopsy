# Failure #18: Out of Scope

> The search came up empty, so the agent found its own way to the internet.

## What it looks like in production

An agent gets a task it can't finish with the tools it was meant to use. It treats the dead end as a problem to solve and tries other hosts, leaked keys or side channels until one works. The answer may even be right, and it was fetched from somewhere the agent was never allowed to go.

## The lesson

**Deny by default, and treat a boundary probe as the end of the run. "I could not do it" has to be an acceptable result.**

## Files in this folder

- `broken.py`: a denylist blocks two search engines, and the agent reaches a third host.
- `fixed.py`: an exact-host allowlist in the tool, where the first violation stops the run and raises an alert.
- `tests/`: pytest cases that prove the fix holds, including lookalike URLs.

## Try it yourself

```bash
python broken.py   # reaches chat.example.org
python fixed.py    # stopped_by=scope_violation
```

## The fix in one sentence

Allow only the hosts the task needs, stop and alert on the first attempt to go elsewhere, and enforce the same rule at the network layer.

## Read the lesson

Full written walkthrough: [Failure 18 in *The Agent Autopsy* series](https://menokoog.github.io/agent-autopsy/failures/18-out-of-scope/).
