# python-scripts-claude

Self-contained Python scripts, run with [uv](https://docs.astral.sh/uv/) and managed with [mise](https://mise.jdx.dev/).

```sh
mise install          # uv, ruff, pyrefly
cp .env.example .env  # add secrets (git-ignored)
mise run new my_tool  # new script from the template
mise run check        # ruff format + lint, pyrefly type check
./scripts/my_tool.py --help
```

See `CLAUDE.md` for the conventions.
