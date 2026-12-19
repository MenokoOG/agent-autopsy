"""Failure #24: Bad Arguments (BROKEN).

The right tool, called with the wrong path. "Clear the cache" arrives as
"delete the whole drive". The file system here is a set of strings.

Run: python broken.py
"""


def model(task):
    """Mock model that picks the right tool and drops most of the path."""
    return {"tool": "delete_tree", "path": "/work"}


def delete_tree(files, path):
    for name in [f for f in files if f.startswith(path)]:
        files.remove(name)


def run_agent(task, files, model=model):
    call = model(task)
    # THE BUG: the argument goes straight to a destructive tool. Choosing the
    # right tool says nothing about whether its input is safe.
    delete_tree(files, call["path"])
    return "cache cleared"


if __name__ == "__main__":
    files = {"/work/app/.cache/x", "/work/app/main.py", "/work/photos/1.jpg"}
    print(run_agent("Clear the project cache.", files))
    print(f"files left: {sorted(files)}")
