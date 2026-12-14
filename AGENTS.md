# Workspace Instructions (OpenClaw)

This repository (`EE471-cicd-playground`) is the Django polls sandbox used for EE 471 Week 12.

## Environment & Tooling
- Python 3.12 virtual environment (on host): `.venv/bin/python`
- Django test command: `python manage.py test polls` (or `.venv/bin/python manage.py test polls`)
- Linting & formatting: `ruff check .`, `ruff format --check .`, and `pre-commit run --all-files`

## Safety & Git Rules
- Never read, print, or commit `.env` or secret tokens.
- Never push directly to `main`; always work on feature branches (e.g. `feat/...`) and open a pull request.
- Follow conventional commits (`feat: ...`, `fix: ...`, `chore: ...`).
