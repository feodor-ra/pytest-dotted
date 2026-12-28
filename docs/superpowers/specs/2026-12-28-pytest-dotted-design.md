# pytest-dotted 0.1.0

Publish a reusable form of the `python-service` test collector. It lets a project put
`example.test.py` next to `example.py` in an importable Python package.

## Scope

- Use the PyPI name `pytest-dotted` and the GitHub repository `feodor-ra/pytest-dotted`.
- Use `addopts = "-p pytest_dotted"` and `python_files = *.test.py` to enable collection.
- Test relative imports, collection with pytest-xdist, and installation from both distributions.
- Use the tooling and release workflow of `fastapi-typed-errors` as a reference.
- Provide English documentation in ASD-STE100 style and a Russian translation.
- Do not publish a release or change `python-service` in this task.

## Approaches

The user chose explicit loading through `addopts`. Do not use `pytest11` auto-loading or
require a `conftest.py`. Keep pytest's Python module collector and load dotted test files
under separate import names. This keeps test functions and fixtures under pytest's control
and does not replace application modules in `sys.modules`.

Support regular importable packages in `src` and flat layouts. Leave other file names to
pytest. Initially support pytest 9 and test Python 3.12 through 3.14. Document the use of a
separate loader and its effect on pytest's assertion output.
