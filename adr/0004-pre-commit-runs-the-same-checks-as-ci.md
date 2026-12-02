# 4. pre-commit runs the same checks locally and in CI

Date: 2026-12-01
Status: Accepted

## Context

The first project's checks ran only in CI, so problems surfaced after a push rather than before a commit. And the list of checks had grown one at a time, without a record of what each was for.

Tools that run checks before each commit:

- **pre-commit:** a Python tool, widely used in Python projects, installed with `uv`. Hooks can run tools from the project's own environment.
- **Lefthook:** a fast Go program, installed with npm or a binary download. Common in JavaScript projects and used in the AI FDE course.
- **Plain git hooks:** no tool, but not shared through the repo and harder to keep the same across machines.

## Decision

Use **pre-commit**, installed as a development dependency with `uv`. The owner works mainly in Python, and MetaBlue projects are Python first.

- Hooks for ruff, mypy, pytest and detect-secrets run from the project's own environment (`uv run ...`), so local and CI versions always match `uv.lock`.
- General file checks come from the `pre-commit-hooks` project, pinned to a version.
- CI runs `uv run pre-commit run --all-files`, the same command a developer runs, plus a package security audit (`pip-audit`), which needs the network and is too slow for every commit.
- Every check is listed with its purpose in [CONTROLS.md](../CONTROLS.md).

## Consequences

- One command checks everything, on a laptop or in CI.
- Commits take a few seconds longer, because tests run on each commit. If the test suite grows slow, slow tests move to CI only.
- Projects with a web interface add Prettier, ESLint, TypeScript and Vitest as pre-commit hooks too, so there is still only one command.
- Hooks can be skipped with `--no-verify`. The rules forbid it, and CI catches anything skipped.
