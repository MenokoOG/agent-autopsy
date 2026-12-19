# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Every PR includes its CHANGELOG entry in the diff.

## [Unreleased]

### Added
- Failures 18 to 24: out of scope, goal misinterpretation, plan order, misquoted result, early quit, stale source and bad arguments, each with runnable `broken.py` and `fixed.py`, tests and a written lesson
- Incidents page and a "Seen in the wild" section on lessons, with 22 public cases linked to their sources
- `scripts/check_upstream.py` to report what changed in Vectara's Awesome AI Agent Failures since the last review
- `THIRD_PARTY_NOTICES.md` crediting that list (Apache 2.0)
- `CLAUDE.md` with the project overview, install, test and lint commands, code style, failure-folder conventions and PR rules for coding agents

## [0.3.0] - 2026-10-07

### Added
- Custom retro-futurist Jekyll theme for the Pages site: home page with a terminal demo, lesson pages with a table of contents and highlighted code, and a checklist that keeps progress in the browser
- Site screenshot in the README
- Failure 17, limit in the prompt: runnable `broken.py` and `fixed.py`, 6 tests and a written lesson
- Failure 16, silent degradation: runnable `broken.py` and `fixed.py`, 6 tests and a written lesson
- Failure 15, memory poisoning: runnable `broken.py` and `fixed.py`, 6 tests and a written lesson
- Failure 14, rubber-stamp verifier: runnable `broken.py` and `fixed.py`, 6 tests and a written lesson
- Failure 13, reasoning-action mismatch: runnable `broken.py` and `fixed.py`, 6 tests and a written lesson
- Written lesson series for all 12 failures, published with GitHub Pages from `docs/`

### Changed
- Removed em dashes from READMEs, code comments, docstrings and lessons (no behavior change)
- LICENSE copyright holder is now the handle M3n0ko0g
- Replaced the `eval` calculator in cases 4 and 6 with an `ast`-based expression parser (numbers and `+ - * / %` only), with tests that reject code
- Flattened the repo: the project now lives at the repository root instead of a nested `agent-autopsy/` folder
- Removed brand references from the README, folder READMEs and LICENSE
- Folder READMEs link to the matching article on the Pages site

## [0.2.0] - 2026-07-19

### Added
- Runnable `broken.py` and `fixed.py` for all 12 failures (mock model by default, no API key or token spend needed; real Anthropic SDK used automatically when `ANTHROPIC_API_KEY` is set)
- `tests/test_fixed.py` for all 12 failures: 53 pytest cases proving each fix holds and each broken version fails the way prod fails
- Folder READMEs for failures #2–#12 following the `docs/STRUCTURE.md` template
- `pytest.ini` (importlib import mode) so the whole suite runs from the repo root

### Changed
- Branding references updated (LAHA)
- Course platform: Udemy references replaced with a written lesson series
- LICENSE copyright holder updated to Lawrence Jefferson II

## [0.1.0] - 2026-05-07

### Added
- Initial repository skeleton
- README with the 12-failure index
- Folder structure for all 12 failures, each with `tests/`
- Failure #1 README as the working template
- `docs/STRUCTURE.md` describing the per-folder pattern
- `docs/adr/0001-record-architecture-decisions.md` 
- `VERSIONING.md` and `DOCUMENTATION.md` placeholders
- LICENSE (MIT), `.env.example`, `.gitignore`, `requirements.txt`, `VERSION`
