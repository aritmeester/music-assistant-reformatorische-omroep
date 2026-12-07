# Contributing

This project is in early development. Check GitHub Issues before starting work and link changes to the corresponding issue.

- Use the verified Music Assistant provider contract and existing conventions.
- Prefer native async interfaces and minimal dependencies.
- Include regression tests and update documentation for behavior changes.
- Never commit credentials, clearance cookies, private infrastructure identifiers or APK binaries.
- Do not implement security challenge bypasses.
- Record architecture decisions and unresolved assumptions in docs/ARCHITECTURE.md.
- Use focused commits and PRs for review; update issues and CHANGELOG.md as work is completed.

## Local development

Use VS Code Dev Containers with Docker, or a Linux environment with Python 3.14, uv and FFmpeg 8+ (see the upstream community template). Reopen the repository in its dev container, or run:

```sh
uv sync
uv run pre-commit install
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
```

Start an isolated development server with `sh scripts/run.sh` and open http://localhost:8095. Do not use production Home Assistant data. The local .data directory is ignored.

The server is pinned to 2.11.0.dev2026120703 from the upstream template. The first CI run must generate the uv.lock artifact; commit a verified lockfile and switch CI/devcontainer to `uv sync --locked` before merging. Do not claim reproducibility until then. To update the pin when stable 2.11 is released, run `uv run python scripts/server_pin.py 2.11.0`, then `uv lock` and rerun checks.

Development tools are adapted from https://github.com/music-assistant/community-provider-template (Apache-2.0). CI additionally uses the official MA base image for FFmpeg/system dependencies. CI status and stable compatibility remain pending (#7).

