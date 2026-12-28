from pathlib import Path
from textwrap import dedent

import pytest


def _package(pytester: pytest.Pytester, layout: str) -> Path:
    root = pytester.path / layout
    package = root / "sample"
    package.mkdir(parents=True)
    (package / "__init__.py").touch()
    (package / "example.py").write_text("VALUE = 42\n", encoding="utf-8")
    pytester.syspathinsert(root)
    return package


def _write_test(package: Path) -> None:
    (package / "example.test.py").write_text(
        dedent(
            """\
            from .example import VALUE


            def test_sibling():
                assert VALUE == 42
            """
        ),
        encoding="utf-8",
    )


@pytest.mark.parametrize("layout", ["src", "."])
def test_collects_dotted_tests_with_relative_imports(pytester: pytest.Pytester, layout: str) -> None:
    package = _package(pytester, layout)
    _write_test(package)
    (package / "test_normal.py").write_text(
        dedent(
            """\
            def test_normal():
                assert True
            """
        ),
        encoding="utf-8",
    )
    pytester.makepyprojecttoml(
        dedent(
            """\
            [tool.pytest.ini_options]
            addopts = "-p pytest_dotted"
            python_files = ["test_*.py", "*.test.py"]
            """
        )
    )
    result = pytester.runpytest()
    result.assert_outcomes(passed=2)


def test_collects_dotted_tests_on_xdist_workers(pytester: pytest.Pytester) -> None:
    package = _package(pytester, "src")
    _write_test(package)
    pytester.makefile(
        ".ini",
        pytest=dedent(
            """\
            [pytest]
            addopts = -p pytest_dotted
            python_files = *.test.py
            pythonpath = src
            """
        ),
    )
    result = pytester.runpytest_subprocess("-n", "2")
    result.assert_outcomes(passed=1)


def test_reports_the_original_import_error(pytester: pytest.Pytester) -> None:
    package = _package(pytester, "src")
    (package / "example.test.py").write_text('raise ValueError("cannot load sample test")\n', encoding="utf-8")
    pytester.makefile(
        ".ini",
        pytest=dedent(
            """\
            [pytest]
            addopts = -p pytest_dotted
            python_files = *.test.py
            """
        ),
    )
    result = pytester.runpytest()
    result.assert_outcomes(errors=1)
    result.stdout.fnmatch_lines(["*ValueError: cannot load sample test*"])


def test_one_import_across_two_sessions(pytester: pytest.Pytester) -> None:
    package = _package(pytester, "src")
    (package / "example.test.py").write_text(
        dedent(
            """\
            from pathlib import Path
            marker = Path(__file__).with_suffix('.marker')
            marker.touch(exist_ok=False)


            def test_loaded_once():
                assert marker.is_file()
            """
        ),
        encoding="utf-8",
    )
    pytester.makefile(
        ".ini",
        pytest=dedent(
            """\
            [pytest]
            addopts = -p pytest_dotted
            python_files = *.test.py
            """
        ),
    )
    assert pytest.main(["-q"]) == pytest.ExitCode.OK
    assert pytest.main(["-q"]) == pytest.ExitCode.OK


def test_leaves_dotted_files_outside_packages_to_pytest(pytester: pytest.Pytester) -> None:
    pytester.makepyfile(test_normal="def test_normal(): pass")
    (pytester.path / "standalone.test.py").write_text("def test_outside_package(): pass\n", encoding="utf-8")
    pytester.makefile(
        ".ini",
        pytest=dedent(
            """\
            [pytest]
            addopts = -p pytest_dotted --import-mode=importlib
            python_files = test_*.py *.test.py
            """
        ),
    )
    result = pytester.runpytest()
    result.assert_outcomes(passed=2)
