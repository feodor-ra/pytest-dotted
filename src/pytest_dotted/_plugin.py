"""Collect ``*.test.py`` files in importable Python packages."""

from __future__ import annotations

import sys
from importlib.util import module_from_spec, spec_from_file_location
from typing import TYPE_CHECKING, override

import pytest

if TYPE_CHECKING:
    from pathlib import Path
    from types import ModuleType


def _package_name(path: Path) -> str:
    parts: list[str] = []
    while (path / "__init__.py").is_file():
        parts.append(path.name)
        path = path.parent
    return ".".join(reversed(parts))


class _DottedModule(pytest.Module):
    @override
    def _getobj(self) -> ModuleType:
        package = _package_name(self.path.parent)
        # The last component has no dots and cannot be a Python identifier.
        filename = self.path.name.encode(errors="surrogatepass").hex()
        name = f"{package}.<dotted-test:{filename}>"
        if name in sys.modules:
            return sys.modules[name]

        spec = spec_from_file_location(name, self.path)
        # A .py path always selects Python's source loader.
        assert spec is not None  # ruff: ignore[assert]
        assert spec.loader is not None  # ruff: ignore[assert]
        module = module_from_spec(spec)
        sys.modules[name] = module
        try:
            spec.loader.exec_module(module)
        except BaseException:
            del sys.modules[name]
            raise
        return module


@pytest.hookimpl(tryfirst=True)
def pytest_pycollect_makemodule(module_path: Path, parent: pytest.Collector) -> pytest.Module | None:
    """Return a module collector for a dotted test file in a regular package."""
    if module_path.name.endswith(".test.py") and _package_name(module_path.parent):
        return _DottedModule.from_parent(parent=parent, path=module_path)
    return None
