---
title: "Failure 24: Bad arguments"
permalink: /failures/24-bad-arguments/
---

# Failure 24: Bad arguments

*The agent meant to clear a cache and passed the top folder.*

## The scenario

A coding agent is asked to clear a project cache. It picks the delete tool, which is correct, and passes a path that covers far more than the cache.

The code is in [`24-bad-arguments`](https://github.com/MenokoOG/agent-autopsy/tree/main/24-bad-arguments). The model is a scripted mock, so it shows the shape of the failure and says nothing about how often a real model does it.

## The bug

From [`broken.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/24-bad-arguments/broken.py):

```python
def run_agent(task, files, model=model):
    call = model(task)
    # THE BUG: the argument goes straight to a destructive tool. Choosing the
    # right tool says nothing about whether its input is safe.
    delete_tree(files, call["path"])
    return "cache cleared"
```

The run:

```text
cache cleared
files left: []
```

## Why it happens

Tool choice and tool input are separate decisions. A schema confirms the path is a string. It cannot say the string is safe.

## The fix

[`fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/24-bad-arguments/fixed.py):

```python
def delete_tree(files, path):
    target = posixpath.normpath(path)
    if target != CACHE_ROOT and not target.startswith(CACHE_ROOT + "/"):
        raise ValueError(f"refused: {target} is outside {CACHE_ROOT}")
    for name in [f for f in files if f == target or f.startswith(target + "/")]:
        files.remove(name)
```

**The tool validates its input.** The caller cannot skip it.

**Normalize before comparing.** `..` segments resolve first.

**Compare whole path segments.** `.cache-keep` is not inside `.cache`.

Run it:

```text
refused: /work is outside /work/app/.cache
files left: ['/work/app/.cache/x', '/work/app/main.py', '/work/photos/1.jpg']
```

## The proof

The tests in [`tests/test_fixed.py`](https://github.com/MenokoOG/agent-autopsy/blob/main/24-bad-arguments/tests/test_fixed.py):

- `test_fixed_refuses_paths_outside_the_cache`
- `test_fixed_clears_the_cache_and_leaves_its_neighbor`
- `test_fixed_agent_reports_the_refusal`
- `test_broken_deletes_everything_under_work`

## Where the fix stops

- **This demo works on strings.** On a real disk, resolve symlinks and handle case-insensitive and Windows paths.
- **A valid path can still be the wrong one.** Show what will be deleted and use a trash folder.
- **Run with less access.** A process that cannot write outside the project cannot delete outside it.

## The takeaway

Validate the arguments inside the tool, because picking the right tool is only half the call.

---

[&larr; Previous: Failure 23]({{ '/failures/23-stale-source/' | relative_url }}) · [Next: The field checklist &rarr;]({{ '/field-checklist/' | relative_url }}) · [All failures]({{ '/' | relative_url }})
