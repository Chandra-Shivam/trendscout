# Concept cards

## Python project layout (Stage 0)
- `pyproject.toml` = project metadata, dependencies and tool config in one file (like `.csproj`).
- `.venv/` = isolated per-project Python + packages. Activate with `source .venv/bin/activate`.
- `pip install -e ".[dev]"` = editable install plus dev extras; code changes apply without reinstalling.
- `src/` layout = tests import the installed package, not loose files, which catches packaging bugs early.
- pytest finds `test_*.py` files and `test_*` functions; a plain `assert` is the check.
