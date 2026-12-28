# pytest-dotted

`pytest-dotted` is a pytest plugin. It collects test files with names such as
`example.test.py`. These files can be in the same Python package as the source files.

## Install and set up the plugin

1. Install the plugin in the test environment.

    ```sh
    uv add --dev pytest-dotted
    ```

    With pip, use `python -m pip install pytest-dotted`.

2. Add these settings to `pyproject.toml`:

    ```toml
    [tool.pytest.ini_options]
    addopts = "-p pytest_dotted"
    python_files = ["*.test.py"]
    ```

    If you use `pytest.ini`, add these settings instead:

    ```ini
    [pytest]
    addopts = -p pytest_dotted
    python_files = *.test.py
    ```

    If `addopts` already has a value, add `-p pytest_dotted` to that value.
    To also collect files such as `test_example.py`, add `test_*.py` to `python_files`.
    To collect files such as `example_test.py`, add `*_test.py`.

3. Make sure that Python can import your package. For a `src` layout, install the
   package in the test environment or set `pythonpath = ["src"]` in the TOML table
   (`pythonpath = src` in `pytest.ini`).

## Run a test

1. Make a directory with these files. Leave `__init__.py` empty.

    ```text
    sample/
      __init__.py
      example.py
      example.test.py
    ```

2. Put this code in `sample/example.py`:

    ```python
    VALUE = 42
    ```

3. Put this code in `sample/example.test.py`:

    ```python
    from .example import VALUE


    def test_value():
        assert VALUE == 42
    ```

4. Run pytest from the directory that contains `sample` and the configuration file.

    ```sh
    python -m pytest
    ```

    pytest reports one passed test.

## How the plugin loads a test file

The plugin gives the test file a different import name in the same package.
Python does not replace the source module with the test module.

## Limits

- Use Python 3.12 or later and pytest 9. The test suite also uses pytest-xdist.
- Use regular packages. These packages have an `__init__.py` file in each
  package directory. The plugin does not handle namespace packages.
- The plugin does not change pytest's file patterns or start automatically.
- The loader does not use pytest's assertion rewriting for `*.test.py` files.
  A failed `assert` in these files can give less information. This limit does
  not apply to standard test files.
