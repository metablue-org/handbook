# Project template

The files every MetaBlue project starts with. They give a new project its documents, checks, CI and issue templates on day one.

## Starting a project

1. Create the repo under `metablue-org` and copy everything in this folder into it, including the hidden `.github` (CI, Dependabot, issue and pull request templates), `.gitattributes`, `.pre-commit-config.yaml` and `.secrets.baseline` files. Don't copy this README.
2. Add the tool settings below to `pyproject.toml`, and add the development tools:
   ```
   uv add --dev ruff mypy pytest pytest-cov pre-commit detect-secrets pip-audit
   uv run pre-commit install
   uv run pre-commit run --all-files
   ```
3. Fill in `docs/SPEC.md`, get it approved, then have the coding agent draft `docs/PLAN.md`.
4. Pick a short project code, add it to the handbook's TRACKER.md, and put it in place of `CODE` in `.github/ISSUE_TEMPLATE/`.
5. Run `scripts/setup_tracker.py` from the handbook to add the shared labels and the phase milestones, and add the repo to the MetaBlue project board.
6. Turn on branch protection for `main` (see the handbook's CONTROLS.md).

## Tool settings for `pyproject.toml`

```toml
[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B", "S"]

[tool.ruff.lint.per-file-ignores]
"tests/**" = ["S101"]  # plain assert is how pytest checks things

[tool.mypy]
python_version = "3.12"
strict = true
files = ["src", "tests"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "--cov=<package_name> --cov-report=term-missing:skip-covered"

[tool.coverage.run]
branch = true

[tool.coverage.report]
fail_under = 80  # the floor set in the MetaBlue handbook's CONTROLS.md
```
