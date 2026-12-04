# How MetaBlue builds software

This is the working process for every MetaBlue project. A person and AI coding agents build the software together. The person decides; the agents do most of the writing, and every step leaves a written record.

For a two-page overview, read [ADLC.md](ADLC.md). This page is the full version.

## Who does what

| Role | Who | Does |
|---|---|---|
| Owner | The project maintainer | Writes or approves the spec, approves each plan, reviews every pull request and approves each merge, decides anything hard to undo |
| Coding agent | Claude Code, Codex or similar | Drafts plans, issues, code, tests and docs; runs the checks; opens pull requests. Merges only when the owner asks, after the owner's review and with checks green. Never turns off a check |
| Reviewer | The owner, plus a second agent for high-risk work | Reads every change before it merges |
| Domain experts | Practitioners (catalogers, selectors, and so on) | Check that the product fits real work. Their feedback can reset the plan |

## The stages

Each stage ends at a gate: a short check, written down, that must pass before the next stage starts.

### 0. Set up (once per project)

Start from the [project template](templates/project/). It gives the project its docs, checks, CI and issue templates on day one.

- `AGENTS.md` holds the project's non-negotiable rules for anyone writing code, human or agent. It's the project's constitution.
- The checks in [CONTROLS.md](CONTROLS.md) are on from the first commit.

**Gate:** CI passes on a clean checkout.

### 1. Spec: what and why

`docs/SPEC.md` says what the product is for, who it serves, what it must and must not do, and how success is measured. It says nothing about how to build it.

**Gate:** the owner approves the spec. Anything still unknown is listed as an open question, not guessed.

### 2. Plan: phases with checkable success criteria

`docs/PLAN.md` splits the work into phases. Each phase ends with something a user can try, and has **success criteria written as checkboxes** that someone can verify without judgment calls ("an eval on 200 records shows zero made-up links", not "links are good").

- Choices about architecture (how data is stored, which services we call, where it runs, which agent framework) each get a decision record (ADR) in `docs/adr/`.
- `docs/TECH_STACK.md` lists the tools and versions the plan relies on.
- Agents draft the plan; the owner approves it before any building starts.

**Gate:** the owner approves the plan, and every architecture choice it makes has an ADR.

### 3. Break down: phases into issues

Each phase becomes a milestone on the [tracker](TRACKER.md). Each slice of work becomes one issue: small enough for one pull request, and useful on its own.

Every issue has:
- **Why:** one or two sentences a non-developer can follow.
- **Done when:** checkbox acceptance criteria.
- **Size, priority and phase**, set on the board.

**Gate:** the next few issues are in "Ready" with clear "done when" lists.

### 4. Build: one issue at a time

1. Pick the top "Ready" issue and move it to "In progress".
2. Branch: `feat/<name>`, `fix/<name>` or `docs/<name>`.
3. Write the test first where it makes sense. A bug fix always starts with a test that fails without the fix.
4. Build the smallest change that meets "done when".
5. Run the checks: `uv run pre-commit run --all-files`. They also run on every commit.
6. Open a pull request using the template: what changed, why it matters to users, how it was tested, `Closes #<issue>`.
7. CI runs the same checks plus a package security audit.
8. Review: the owner reads every pull request. High-risk changes also get a review from the strongest available model (see "Choosing a model" below).
9. The owner approves the merge, and either merges or asks the agent to. An agent merges only on the owner's request for that pull request, and only once its checks are green. The issue closes itself. (The pull request itself updates `docs/STATUS.md`, ticks the phase's criteria in `docs/PLAN.md` that it satisfies, and adds a line to `CHANGELOG.md`.)

**Gate:** checks green, the owner has reviewed it and approved the merge.

### 5. Evaluate: AI features prove themselves

Any feature where a model makes a judgment needs an eval: a fixed test set with known right answers, scored the same way every time, and compared with a simple baseline (usually one plain prompt to the same model). See [AI_SYSTEMS.md](AI_SYSTEMS.md).

- Unit tests prove the code works. Evals prove the AI part is good enough. Both are required.
- Eval results are saved with the date, models, cost and the test set's version, so later runs can be compared.

**Gate:** the phase's eval targets are met, or the owner accepts a written reason why not.

### 6. Deliver: close the phase

A phase is done when every one of its success criteria is ticked.

- Tag a release and update `CHANGELOG.md`.
- Write a delivery brief in `docs/briefs/`: one or two pages, plain language, covering what was built, why it matters, how we know it works, what it took and what's next.
- Record the effort (tokens, cost, time) for the phase.
- Demo it to the people it's for, when there are people to show.

**Gate:** all criteria ticked, brief published.

### 7. Learn: improve the process

After each phase, note what slowed us down or went wrong. Fix the cause in the project's `AGENTS.md`, or in this handbook if it applies to every project. Handbook changes are logged in its [CHANGELOG](CHANGELOG.md), and big ones get an ADR.

## Rules that hold at every stage

- **Never weaken a check to get green.** Don't lower a threshold, skip a hook (`--no-verify`), add an ignore or exclude a file to make a check pass. Fix the cause. If a check is wrong, change it in its own pull request with a reason.
- **Tests never call live services.** Models, web APIs and databases are replaced with recorded responses or stubs, so tests are free, fast and repeatable.
- **Docs move with the code.** A change that makes a doc wrong fixes the doc in the same pull request.
- **Small and reversible first.** Prefer the change that is easy to undo. Ask the owner before anything that is hard to undo or visible outside the repo.
- **Plain language.** Commits, pull requests, issues and briefs explain what changed and why it matters in words a non-developer can follow.
- **Secrets stay out.** No keys, tokens, `.env` files or downloaded data in the repo.

## Choosing a model for coding work

Use the strongest model for work that is hard to undo: architecture, the data model, agent and tool design, safety rules, eval design, prompt-injection defenses and reviews. Use a mid-size model for most UI, API and test code, and a small model for mechanical sweeps. When it's borderline, move up a model and effort level.

## How the documents fit together

| Document | Answers | Changes when |
|---|---|---|
| `AGENTS.md` | What rules must every change follow? | Rarely, after a lesson learned |
| `docs/SPEC.md` | What are we building, and for whom? | The product direction changes |
| `docs/PLAN.md` | In what order, and how do we know each phase is done? | A phase starts, finishes or is re-planned |
| `docs/TECH_STACK.md` | What do we build it with? | A tool is added or replaced (with an ADR) |
| `docs/STATUS.md` | What works today? | Every merged change that a user would notice |
| `docs/adr/` | Why did we choose this? | Each architecture decision |
| `docs/briefs/` | What did a phase deliver, in plain words? | Each phase or major delivery |
| `CHANGELOG.md` | What changed, release by release? | Every merged change |
| The tracker | What's next, and who is doing it? | Daily |
