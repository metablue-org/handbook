# Rules for AI coding agents in this repo

These rules apply to any coding agent (Claude Code, Codex and others) and to the humans directing them.

This project follows the [MetaBlue handbook](https://github.com/metablue-org/handbook): its process (spec, plan, issues, build, evaluate, deliver), controls and standards. The rules below add what is specific to this project.

## Project documents

- [docs/SPEC.md](docs/SPEC.md): what we're building and for whom.
- [docs/PLAN.md](docs/PLAN.md): phases with success criteria. Tick a criterion only when it is verified.
- [docs/STATUS.md](docs/STATUS.md): what works today. Update it with every change a user would notice.
- [docs/TECH_STACK.md](docs/TECH_STACK.md): the tools we build with.
- [docs/adr/](docs/adr/) and [docs/briefs/](docs/briefs/): decisions and delivery briefs.
- Work is tracked as GitHub issues on the MetaBlue project board. Issue titles start with `[CODE]`, this project's code (listed in the handbook's TRACKER.md). Every pull request closes an issue.

## How we work

1. **Trade-offs before code.** Before a non-trivial change, explain the options and why you picked one, in plain language.
2. **Plan, then wait.** When asked to plan, write or update `docs/PLAN.md` with phases and checkable success criteria, then stop for the owner's approval.
3. **Small slices.** One issue, one branch, one pull request, with tests: `feat/<name>`, `fix/<name>`, `docs/<name>`, `chore/<name>`.
4. **Decision records.** Any change to architecture gets an ADR in `docs/adr/`.
5. **Plain-language summaries.** Commits and pull requests say what changed and why it matters to users.
6. **Tests without live calls.** Recorded responses or fakes only.
7. **Checks pass before commit:** `uv run pre-commit run --all-files`. Never skip them with `--no-verify`, and never lower a threshold, add an ignore or exclude a file to get green.
8. **Merge only when asked.** Open the pull request; the owner reviews it. Merge only when the owner asks you to merge that pull request, and only once its checks are green.

## Design rules for the product

<!-- The project's non-negotiables. For AI features, start from the handbook's AI_SYSTEMS.md. -->

## Never commit

`.env`, API keys or tokens, downloaded data, or personal notes files.
