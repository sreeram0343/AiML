# Python Engineering Workspace

Structured Python learning environment configured with reproducible dependency management, strict static typing, formatting, linting, automated testing, and continuous integration.

## Learning Objectives

- Build strong fluency in core, intermediate, and advanced Python 3.13.
- Practice writing clean, typed, testable, and maintainable code.
- Strengthen problem-solving skills through algorithms and data structures.
- Apply software engineering workflows while building real Python and AI engineering projects.

## Technology Stack

- Runtime: Python 3.13 (`.python-version`)
- Package and environment manager: `uv` with lockfile (`uv.lock`)
- Application dependency: FastAPI
- Formatting and linting: Ruff
- Static type checking: Mypy (strict mode)
- Testing: Pytest
- Continuous integration: GitHub Actions (`.github/workflows/python-ci.yml`)

## Environment Setup

Run all commands from the `python/` directory in PowerShell.

1. Confirm `uv` is available:

   ```powershell
   uv --version
   ```

2. Create the isolated virtual environment and install exact locked dependencies:

   ```powershell
   uv sync --locked
   ```

3. Verify the Python interpreter and environment isolation:

   ```powershell
   uv run python --version
   uv run python -c "import sys; print(sys.executable); print('isolated:', sys.prefix != sys.base_prefix)"
   ```

Dependencies are installed into `python/.venv/`. Avoid installing project packages globally or mixing `pip` with `uv`.

## Directory Structure

```text
python/
|-- .gitignore            # Excludes virtual environments, caches, secrets, and build artifacts
|-- .python-version       # Pins Python 3.13 for uv
|-- pyproject.toml        # Project metadata, dependencies, Ruff, Mypy, and pytest config
|-- README.md             # Workspace documentation
|-- uv.lock               # Locked dependency versions for reproducible installs
|-- src/
|   `-- python_foundations/
|       `-- __init__.py   # Package entry point
|-- foundations/          # Core Python language fundamentals
|-- intermediate/         # OOP, dataclasses, iterators, decorators, packaging
|-- advanced/             # Asyncio, concurrency, advanced typing, API patterns
|-- leetcode/             # Algorithm and data-structure practice
|-- projects/             # Standalone Python and AI engineering applications
`-- tests/                # Automated pytest suite
    `-- test_environment.py
```

## Development Commands

| Task | Command |
| --- | --- |
| Sync locked environment | `uv sync --locked` |
| Run the starter entry point | `uv run python-foundations` |
| Format code | `uv run ruff format .` |
| Check formatting only | `uv run ruff format --check .` |
| Run linter | `uv run ruff check .` |
| Run strict type checks | `uv run mypy .` |
| Run tests | `uv run pytest` |
| Run tests with verbose output | `uv run pytest -v` |
| Verify lockfile matches `pyproject.toml` | `uv lock --check` |

## Code Quality Workflow

All quality tools are configured in `pyproject.toml`:

- **Ruff** enforces an 88-character line length, `py313` target syntax, double quotes, space indentation, and lint rule sets `E`, `F`, `I`, `B`, `UP`, and `SIM`.
- **Mypy** runs against Python 3.13 with `strict = true`, catching missing annotations, incompatible types, and unsafe patterns before runtime.

Run these checks before committing changes:

```powershell
uv run ruff format .
uv run ruff check .
uv run mypy .
uv run pytest
```

## Testing Instructions

Pytest is configured with `testpaths = ["tests"]` in `pyproject.toml`.

- Run all tests:

  ```powershell
  uv run pytest
  ```

- Run a specific test file:

  ```powershell
  uv run pytest tests/test_environment.py
  ```

The included smoke test (`tests/test_environment.py`) verifies Python 3.13+, virtual environment isolation, and availability of `fastapi` and `python_foundations`.

## Learning Progress Checklist

- [x] Configure `.gitignore` for Python and local secrets
- [x] Set up isolated Python 3.13 environment with `uv` and `uv.lock`
- [x] Configure Ruff formatting, Ruff linting, and strict Mypy
- [x] Create learning directory structure
- [x] Configure Pytest and add environment smoke test
- [ ] Complete core Python topics in `foundations/`
- [ ] Complete intermediate topics in `intermediate/`
- [ ] Complete advanced and async topics in `advanced/`
- [ ] Practice algorithms and data structures in `leetcode/`
- [ ] Build end-to-end applications in `projects/`
