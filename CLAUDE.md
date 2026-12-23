# python-scripts

A collection of standalone Python scripts, each written for a specific task.

## Rules

- **Never commit secrets** (API keys, tokens, credentials). Secrets go in `.env` (git-ignored), which mise loads into the environment. Document new variables in `.env.example` without values. Scripts read them with `os.environ`, never hard-coded.
- **mise** manages tools (`uv`, `ruff`, `pyrefly`), environment variables and commands. Add new recurring commands as tasks in `mise.toml` instead of shell scripts.
- **uv** runs scripts. Each script is **self-contained**: its dependencies and `requires-python` go in its PEP 723 header (`# /// script`). There is no shared `pyproject.toml`. Add deps with `uv add --script scripts/<name>.py <pkg>`.
- **typer** handles CLI options (use `Annotated[...]` style).
- **Type hints** on all functions; **pyrefly** must pass.
- **ruff** formats code and sorts imports; lint must pass.

## Layout

- `scripts/` holds one file per script. Start a new one from `scripts/_template.py` with `mise run new <name>`.
- Scripts are executable (`#!/usr/bin/env -S uv run --script`). Run them as `./scripts/<name>.py`, or as `mise exec -- ./scripts/<name>.py` when they need `.env` vars (or rely on mise shell activation).

## Commands

- `mise run check [files...]`: format, lint and type-check (default: `scripts/*.py`). Run it before finishing any change.
- `mise run fmt`, `mise run lint`, `mise run typecheck`: the individual steps.
- `typecheck` runs `uv sync --script` per file and points pyrefly at that script's own environment, so third-party imports resolve.
