# 3. GitHub Issues and Projects as the tracker

Date: 2026-12-01
Status: Accepted

## Context

The lifecycle breaks each phase into small issues that are worked one at a time, in the style of tools like Linear. We need a tracker that:

- costs nothing and has no low cap on issues,
- is public alongside the code, so anyone can follow an issue to the pull request that closed it,
- coding agents can read and write from the command line,
- has structure: status, priority, size, phases, parent and child issues, board and roadmap views.

Options considered:

| Option | Cost | Fit |
|---|---|---|
| Linear | Free tier caps at 250 issues | The best experience, but the cap would be hit within months and the work would sit apart from the code |
| Jira | Free for small teams | Heavy, and not liked by the owner |
| Plane (open source, Linear-like) | Free, hosted or self-hosted | Good structure, but another tool, with history separate from the repo |
| GitHub Issues and Projects | Free, no issue cap | Issues, pull requests and CI in one place; organization-wide boards with custom fields; sub-issues; milestones; the `gh` command-line tool |

## Decision

Use GitHub Issues in each repo, with one organization-wide GitHub Project board for all MetaBlue work. Phases are milestones. Status, priority and size are board fields. How it's used is set out in [TRACKER.md](../TRACKER.md).

## Consequences

- Every change can be traced: plan, issue, pull request, CI run and merge.
- Coding agents create and update issues with `gh`, so planning and building happen in the same flow.
- GitHub's board is less polished than Linear's. We accept that in exchange for no cost and one place for everything.
- Managing the board from the command line requires the `project` permission on the GitHub login (`gh auth refresh -s project`).
