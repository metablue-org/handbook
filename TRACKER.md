# The tracker: GitHub Issues and Projects

All MetaBlue work is tracked in GitHub: issues in each project's repo, gathered on one organization-wide board. It's free, it has no cap on the number of issues, and every issue links straight to the pull request that closed it.

See [ADR 0003](adr/0003-github-issues-and-projects-as-tracker.md) for why we chose it.

## How the pieces map

| Idea | In GitHub | Example |
|---|---|---|
| A project | A repository, with a short code | `cataloging-assistant`, code `CA` |
| A phase in `docs/PLAN.md` | A milestone in that repo, with a target date | "Phase 1: Cataloging workbench" |
| A larger piece of a phase | A parent issue with sub-issues | "Vocabulary database" |
| One slice of work, one pull request | An issue, its title starting with the project code | "[VOC] Add LCGFT to the vocabulary database" |
| Kind of work | Issue type: Feature, Task or Bug | Feature |
| Where it is | The board's Status field | In progress |

## The board

One organization project, **MetaBlue**, holds issues from every repo.

| Field | Values | Used for |
|---|---|---|
| Status | Backlog, Ready, In progress, In review, Done | Where the work stands |
| Priority | Urgent, High, Medium, Low | What to pick next |
| Size | XS, S, M, L | Rough effort. Anything bigger than L gets split |
| Phase | The repo's milestone | Which phase it belongs to |

Views, each sorted by priority:
- **All:** every issue, with its project, type, phase, priority and size.
- **Board:** columns by Status, for daily work.
- **Plan:** a table grouped by phase, for the big picture. (A roadmap view needs start and end dates on every issue, which we don't keep.)
- **Ready:** only the Ready issues, for picking the next one.

Workflows keep Status current without anyone moving cards:
- A new item starts in **Backlog**.
- Linking a pull request to an issue moves it to **In review**.
- Merging the pull request or closing the issue moves it to **Done**.
- New open issues are added to the board automatically. GitHub's free plan allows one auto-add rule, which covers `cataloging-assistant`; every repo's issue templates also name the board, so issues opened from a template land on it too. Issues created another way are added by hand or with `gh project item-add`.

## Project codes

Every issue title starts with its project's code in square brackets, so it's clear which project an issue belongs to wherever it appears: on the board, in notifications and in search.

| Code | Repository |
|---|---|
| `HB` | `handbook` |
| `CA` | `cataloging-assistant` |
| `VOC` | `vocabulary` |

A new project picks a short code, adds it here, and puts it in its issue templates. Issue numbers are GitHub's own, are counted per repo and never change, so the order of work comes from the Priority field, not from the number.

## How an issue moves

1. **Backlog:** written down, not yet clear enough to start.
2. **Ready:** it has a "Why" and a "Done when" list, a size and a priority.
3. **In progress:** someone (person or agent) has a branch open for it.
4. **In review:** a pull request with `Closes #<number>` is open.
5. **Done:** the pull request merged, and the issue closed itself.

## Writing a good issue

Use the repo's issue templates. Every issue has a title starting with its project code, and says:

- **Why:** one or two sentences a non-developer can follow.
- **Done when:** a checkbox list that anyone could verify.
- **Notes:** links to the spec, plan section or ADR it comes from.

Coding agents create issues with the `gh` command-line tool from the approved plan, with the project code in each title, add them to the board, and the owner checks them before they move to Ready.

## Labels

Labels describe the area of the code, not status or priority (those are board fields). Each repo keeps a short list. Shared labels:

| Label | Meaning |
|---|---|
| `needs-decision` | Blocked on a choice by the owner |
| `needs-expert` | Needs input from a domain expert, such as a cataloger |
| `ai-eval` | Changes model behavior, so the eval should be re-run |
| `good first issue` | Small and well-described, suitable for a new contributor (GitHub's standard name) |

## Setting it up

`scripts/setup_tracker.py` creates the shared labels and the phase milestones in a repo, and creates the board with its Priority and Size fields. GitHub has no command for views and workflows, so those are set once by hand, with the steps in that script's help text.
