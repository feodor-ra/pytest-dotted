"""Run the published documentation example against an installed distribution."""

import re
import subprocess  # ruff: ignore[suspicious-subprocess-import]  # Run the local Python interpreter.
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from textwrap import dedent


def _blocks(text: str, language: str) -> list[str]:
    pattern = rf"^[ \t]*```{language}\n(.*?)^[ \t]*```$"
    return [dedent(block) for block in re.findall(pattern, text, re.MULTILINE | re.DOTALL)]


def main() -> None:
    """Check the TOML and INI examples in both languages."""
    docs = Path(__file__).resolve().parents[1] / "docs"
    for locale in ("en", "ru"):
        guide = (docs / locale / "index.md").read_text(encoding="utf-8")
        source, test = _blocks(guide, "python")
        for language, filename in (("toml", "pyproject.toml"), ("ini", "pytest.ini")):
            (config,) = _blocks(guide, language)
            with TemporaryDirectory() as temp:
                root = Path(temp)
                (root / filename).write_text(config, encoding="utf-8")
                package = root / "sample"
                package.mkdir()
                (package / "__init__.py").touch()
                (package / "example.py").write_text(source, encoding="utf-8")
                (package / "example.test.py").write_text(test, encoding="utf-8")
                subprocess.run([sys.executable, "-m", "pytest", "-q", "--strict-config"], cwd=root, check=True)


if __name__ == "__main__":
    main()
