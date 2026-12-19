"""Failure #24: Bad Arguments (FIXED).

The tool checks its own input. The path is normalized first, and must be the
cache folder or something inside it.

Run: python fixed.py
"""
import posixpath

CACHE_ROOT = "/work/app/.cache"


def model(task):
    """Mock model that picks the right tool and drops most of the path."""
    return {"tool": "delete_tree", "path": "/work"}


def delete_tree(files, path):
    target = posixpath.normpath(path)
    if target != CACHE_ROOT and not target.startswith(CACHE_ROOT + "/"):
        raise ValueError(f"refused: {target} is outside {CACHE_ROOT}")
    for name in [f for f in files if f == target or f.startswith(target + "/")]:
        files.remove(name)


def run_agent(task, files, model=model):
    call = model(task)
    try:
        delete_tree(files, call["path"])
    except ValueError as error:
        return str(error)
    return "cache cleared"


if __name__ == "__main__":
    files = {"/work/app/.cache/x", "/work/app/main.py", "/work/photos/1.jpg"}
    print(run_agent("Clear the project cache.", files))
    print(f"files left: {sorted(files)}")
