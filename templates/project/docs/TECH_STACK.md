# Tech stack

The tools the plan relies on. Changing one of these needs a decision record in [docs/adr/](adr/).

Last reviewed: YYYY-MM-DD.

| Part | Tool | Why | Record |
|---|---|---|---|
| Language | Python 3.12 | | |
| Packages and environments | uv | One lock file for every machine | |
| Tests | pytest with pytest-cov (80% floor) | Recorded responses instead of live calls | |
| Checks | pre-commit running ruff, mypy (strict), detect-secrets and pytest; pip-audit in CI | Same checks locally and in CI | [Handbook CONTROLS](https://github.com/metablue-org/handbook/blob/main/CONTROLS.md) |
| CI | GitHub Actions | | |
| Model access | Through the project's own gateway module; models set in a config file | Any model, chosen by the eval | |
