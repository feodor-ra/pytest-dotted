# pytest-dotted Implementation Plan

> **For agentic workers:** Use executing-plans for inline work. Check each step after verification.

**Goal:** Prepare version 0.1.0 in a separate public GitHub repository.

**Architecture:** A pytest collection hook returns a `pytest.Module` subclass for `*.test.py` in regular packages. The subclass loads the test with a distinct import name in its own package.

**Tech Stack:** Python 3.12+, pytest 9, uv, Ruff, ty, GitHub Actions, and MkDocs Material.

**Spec:** [Design](../specs/2026-12-28-pytest-dotted-design.md).

## Steps

- [x] Add tests for normal collection, relative imports, both configuration formats, xdist, and a failed import. Run them without the plugin.
- [x] Implement `pytest_dotted`. Run the test suite and check branch coverage.
- [x] Add bilingual docs and configure CI, Pages, and PyPI Trusted Publishing. Build the docs and install both distributions in clean environments.
- [ ] Sign the initial commit. Create the public GitHub repository, push `main`, and check CI and Pages. Do not create a release.
