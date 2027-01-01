import importlib
import sys


def test_environment_is_ready() -> None:
    """Verify Python 3.13 isolation and core package availability."""
    assert sys.version_info >= (3, 13)
    assert sys.prefix != sys.base_prefix

    fastapi = importlib.import_module("fastapi")
    package = importlib.import_module("python_foundations")

    assert fastapi.__version__
    assert callable(package.main)
