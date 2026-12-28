# pytest-dotted

**English** · [Русский](https://github.com/feodor-ra/pytest-dotted/blob/main/README.ru.md)

[![PyPI - Version](https://img.shields.io/pypi/v/pytest-dotted)](https://pypi.org/project/pytest-dotted/)
![PyPI - Python Version](https://img.shields.io/pypi/pyversions/pytest-dotted)
[![CI](https://github.com/feodor-ra/pytest-dotted/actions/workflows/ci.yml/badge.svg)](https://github.com/feodor-ra/pytest-dotted/actions/workflows/ci.yml)
[![Coverage Status](https://coveralls.io/repos/github/feodor-ra/pytest-dotted/badge.svg?branch=main)](https://coveralls.io/github/feodor-ra/pytest-dotted?branch=main)
[![Docs](https://img.shields.io/badge/docs-mkdocs-blue)](https://feodor-ra.github.io/pytest-dotted/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](https://github.com/feodor-ra/pytest-dotted/blob/main/LICENSE)

Collect `*.test.py` files in Python packages with pytest. Put a test file such
as `example.test.py` next to its source file, `example.py`.

Install `pytest-dotted` as a test dependency. Add these settings to `pyproject.toml`:

```toml
[tool.pytest.ini_options]
addopts = "-p pytest_dotted"
python_files = ["*.test.py"]
```

See the [documentation](https://feodor-ra.github.io/pytest-dotted/) for the
`pytest.ini` settings, a test example, and the limits.
