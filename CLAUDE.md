# CLAUDE.md

Guidance for coding agents working in this repository.

## Project overview

Agent Autopsy is an open-source teaching repo with 24 ways AI agents fail in production. Each failure is a self-contained folder with a runnable `broken.py` that shows the bug, a `fixed.py` that shows the fix, a folder README and tests that prove the fix holds. A Jekyll site in `docs/` publishes a written lesson for every failure through GitHub Pages. Scripts that call a model use a built-in mock by default and the rest are offline simulations, so nothing needs an API key or costs money to run.

## Stack

- Python (CI uses 3.12). Runtime dependencies: `anthropic`, `python-dotenv`, `requests`. Test dependency: `pytest`.
- `ruff` and `mypy` are used in CI but are not listed in `requirements.txt`. Install them yourself when you lint locally.
- Jekyll with a custom theme in `docs/` (layouts, includes, SCSS and JS under `docs/assets/`). CI builds the site and checks that incidents render.
- GitHub Actions: `.github/workflows/ci.yml`.

## Commands

Run everything from the repository root.

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install ruff mypy                               # CI installs these separately
cp .env.example .env                                # optional, only for real model calls

# Run one failure
python 01-runaway-loop/broken.py
python 01-runaway-loop/fixed.py

# Tests (all 24 folders)
pytest --maxfail=1 --disable-warnings -q

# Lint
ruff check .

# Type check, one file at a time (each folder reuses the module names broken and fixed)
for f in [0-9]*/*.py [0-9]*/tests/*.py scripts/*.py tests/*.py; do mypy "$f" --ignore-missing-imports; done
```

There is no build step for the Python code. CI runs install, `ruff check .`, the mypy loop and `pytest`, in that order, plus a separate site build. Run the three Python checks before you commit.

Not confirmed: no `ruff` or `mypy` configuration file exists, so both run with default settings. There is no documented way to build or preview the Jekyll site locally.

## Code style

- Each `broken.py` and `fixed.py` runs standalone. Keep files under 100 lines where possible, so a lesson reads in one sitting.
- Keep the diff between `broken.py` and `fixed.py` small and obvious. Comment only where the lesson lives, and mark the bug in `broken.py` with a `THE BUG:` comment.
- Scripts that call a model define `real_model` (the Anthropic SDK, used only when `ANTHROPIC_API_KEY` is set) and `mock_model` (deterministic, used otherwise). Folders 01 to 07, 10 and 11 do this. The other folders, including 18 to 24, are offline simulations with no model call. Never make a test depend on a network call or a key.
- Open each script with a docstring that names the failure number and says whether it is the broken or the fixed version.
- Do not use em dashes in code, comments, docstrings or docs. The repo removed them in 0.3.0.
- Never commit `.env` or any real key. `.env.example` holds placeholders only. Use `example.com` addresses and similar placeholders for sample data.

## How failure modes are structured

Folder layout, one folder per failure at the repository root:

```
NN-failure-name/
├── README.md          # what it is, why it matters, the fix in one sentence
├── broken.py          # the bug, runnable
├── fixed.py           # the fix, minimal diff from broken.py
└── tests/
    └── test_fixed.py  # proves the fix holds and the broken version fails
```

Naming:

- `NN` is a two-digit number and `failure-name` is lowercase kebab-case, for example `09-amnesia-bug`.
- The same slug names the lesson page `docs/failures/NN-failure-name.md`. Its front matter has `title` and `permalink: /failures/NN-failure-name/`.
- The folder README title is `# Failure #N: The Name`. Section order is defined in `docs/STRUCTURE.md`.

Tests:

- Tests load `broken.py` and `fixed.py` by file path under a unique module name per lesson (for example `lesson01_broken`), because every folder reuses the same file names. `pytest.ini` sets `--import-mode=importlib` for the same reason.
- Write one test per failure mode the fix prevents. Tests fail against `broken.py` and pass against `fixed.py`.

Adding a failure means all of these change together:

1. The new `NN-failure-name/` folder with its four files.
2. The lesson page in `docs/failures/`.
3. An entry in `docs/_data/failures.yml` (it drives the home index, article headers and prev/next links).
4. The failure list in the top-level `README.md`.
5. A `CHANGELOG.md` entry.

## Branch and PR conventions

- Never commit to `main`. Work on a feature branch and open a pull request into `main`.
- CI runs on pull requests into `main` and on pushes to `main` and `claude/**` branches. All checks must pass before merge.
- Every pull request includes its `CHANGELOG.md` entry under `[Unreleased]` (Keep a Changelog format, Semantic Versioning). The `VERSION` file holds the current release.
- Update `README.md` and any doc a change makes stale in the same pull request.
- Agent-private files (`PROJECT.md`, `log/`, `.claude/`, `CLAUDE.local.md`) stay out of the repository. Keep them in your local `.git/info/exclude`.
