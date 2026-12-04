# Controls: the checks every MetaBlue project runs

Every check here is listed with the problem it prevents. If a check doesn't prevent a real problem, it doesn't belong. If a real problem keeps slipping through, a check gets added here first and then in each project.

## Layers

No single layer is enough, because each one can be skipped or missed. Together they catch almost everything.

| Layer | When it runs | What it catches | Can it be skipped? |
|---|---|---|---|
| 1. Rules in `AGENTS.md` | While the code is written | Design mistakes no tool can see | Yes; review backs it up |
| 2. pre-commit hooks | Every `git commit` | Formatting, lint, types, secrets, failing tests | Yes, with `--no-verify`, which the rules forbid |
| 3. CI on GitHub | Every push and pull request | Everything in layer 2, plus known security holes in packages | No |
| 4. Branch protection | Merging to `main` | Merging with failing CI or without a pull request | Only by an admin |
| 5. Human review | Every pull request | Wrong approach, unclear code, missing tests, doc drift | No: the owner reviews every pull request and approves each merge |

One command runs layers 2 and 3 locally:

```
uv run pre-commit run --all-files
```

CI runs the same command, so "passes on my machine" and "passes in CI" mean the same thing.

## Python checks

| Check | Tool | Prevents | Where |
|---|---|---|---|
| Formatting | `ruff format` | Noisy diffs and arguments about style | pre-commit, CI |
| Lint and common bugs | `ruff check` with rule sets E, F, I, UP, B, S | Unused code, unsorted imports, outdated syntax, likely bugs (B), common security mistakes (S) | pre-commit, CI |
| Types | `mypy --strict` | Passing the wrong kind of value; `None` where a value is expected | pre-commit, CI |
| Tests | `pytest` | Breaking something that used to work | pre-commit, CI |
| Test coverage floor | `pytest-cov`, fails below 80% | Code no test ever runs | pre-commit, CI |
| Secrets | `detect-secrets` | API keys and tokens committed by accident | pre-commit, CI |
| File hygiene | `pre-commit-hooks`: large files, merge-conflict markers, private keys, broken YAML or TOML, trailing spaces | Committing data dumps, half-merged files or broken config | pre-commit, CI |
| Package security holes | `pip-audit` | Shipping a dependency with a published vulnerability | CI |
| Dependency updates | Dependabot, weekly | Falling behind on security fixes | GitHub |

**Coverage is a floor, not a goal.** 80% is the minimum. A test that runs code without checking its result raises coverage and proves nothing; reviews look for that.

**Why mypy and not Pyright:** both catch the same kinds of mistakes in strict mode. mypy is a Python package and installs with `uv`; Pyright needs Node.js. Either is fine. MetaBlue uses mypy so Python-only projects need no Node.

## Web app checks (for projects with a web interface)

These switch on when a project gets its first web screen.

| Check | Tool | Prevents | Where |
|---|---|---|---|
| Formatting | Prettier | Noisy diffs | pre-commit, CI |
| Lint | ESLint | Common bugs and unsafe patterns | pre-commit, CI |
| Types | `tsc --noEmit` in strict mode, no `any` | Wrong kinds of values reaching the screen | pre-commit, CI |
| Unit tests and coverage | Vitest, 80% floor | Breaking a component | pre-commit, CI |
| End-to-end tests | Playwright | Breaking a whole user journey | CI |
| Accessibility | axe, inside Playwright | Screens that people using assistive technology can't use (WCAG 2.1 AA) | CI |

## AI checks

Checks for model-driven features are in [AI_SYSTEMS.md](AI_SYSTEMS.md). In short: tests use recorded model responses and never call a live model; evals run on demand and their results are saved; code checks every rule that can be checked without a model.

## Rules about the checks

- **Never weaken a check to get green.** No lowered thresholds, no new ignores, no excluded files and no `--no-verify` to make a failure go away. Fix the cause.
- **Changing a control is a change of its own.** Loosen or remove a check only in its own pull request, explaining which problem it no longer needs to prevent, and update this page.
- **Pin versions.** Hook versions are pinned in `.pre-commit-config.yaml` and updated on purpose, not silently.
- **Exceptions are local and explained.** If one line truly needs an exception (`# noqa: S603`, for example), the comment says why.

## Turning on branch protection

Branch protection is a GitHub setting, not a file, so each project turns it on once:

- Require a pull request before merging to `main`.
- Require the CI check to pass.
- Don't allow force pushes to `main`.
