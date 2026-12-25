"""Shared helpers: load a bundled script by file path, read a fixture."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "skills" / "geo" / "scripts"
FIXTURES = Path(__file__).resolve().parent / "fixtures"


def load_script(name):
    """Import skills/geo/scripts/<name>.py, which is a script and not a package."""
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def fixture_text():
    def read(name):
        return (FIXTURES / name).read_text(encoding="utf-8")

    return read
