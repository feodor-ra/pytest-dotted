# pytest-dotted

[English](README.md) · **Русский**

[![PyPI - Version](https://img.shields.io/pypi/v/pytest-dotted)](https://pypi.org/project/pytest-dotted/)
![PyPI - Python Version](https://img.shields.io/pypi/pyversions/pytest-dotted)
[![CI](https://github.com/feodor-ra/pytest-dotted/actions/workflows/ci.yml/badge.svg)](https://github.com/feodor-ra/pytest-dotted/actions/workflows/ci.yml)
[![Coverage Status](https://coveralls.io/repos/github/feodor-ra/pytest-dotted/badge.svg?branch=main)](https://coveralls.io/github/feodor-ra/pytest-dotted?branch=main)
[![Документация](https://img.shields.io/badge/docs-mkdocs-blue)](https://feodor-ra.github.io/pytest-dotted/ru/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

Плагин собирает тесты из файлов `*.test.py` внутри Python-пакетов. Такой файл,
например `example.test.py`, можно положить рядом с исходным файлом `example.py`.

Установите `pytest-dotted` как тестовую зависимость. Добавьте настройки в `pyproject.toml`:

```toml
[tool.pytest.ini_options]
addopts = "-p pytest_dotted"
python_files = ["*.test.py"]
```

В [документации](https://feodor-ra.github.io/pytest-dotted/ru/) есть настройки
для `pytest.ini`, пример теста и список ограничений.
