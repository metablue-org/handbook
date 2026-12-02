# 2. Our own lightweight lifecycle, borrowing from Spec Kit and course practice

Date: 2026-12-01
Status: Accepted

## Context

MetaBlue projects are built by one maintainer working with AI coding agents. Before this handbook, the first project (the Cataloging Assistant) had good pieces: rules for agents in `AGENTS.md`, decision records, delivery briefs and CI checks. But they had grown one at a time, and there was no single description of how work moves from idea to release. Every new MetaBlue tool needs the same process, written down.

We looked at three starting points (checked 2026-12-01):

**GitHub Spec Kit** ([github/spec-kit](https://github.com/github/spec-kit), MIT license, version 1.4.6). It's a command-line tool and a set of agent commands for "spec-driven development": a project constitution, then for each feature a spec, clarifying questions, a technical plan, a task list, a consistency check and implementation. It supports dozens of coding agents, including Claude Code.
- Strengths: a clear, widely known sequence; the agent clarifies before planning; a check that the spec, plan and tasks agree.
- Weaknesses for us: it produces a set of files for every feature, which is heavy for small slices. It works through its own installed command set, and its state lives in its own folder. Its core has no link to an issue tracker. It also doesn't cover evals, cost tracking or delivery to users.

**The practice taught in Ed Donner's AI FDE course** (public repos [ed-donner/undercover](https://github.com/ed-donner/undercover) and [ed-donner/bench](https://github.com/ed-donner/bench)). These are a handful of short Markdown docs (SPEC, TECH_STACK, CODE_STANDARDS, PROCESS, STATUS, and a PLAN the agent writes), plus one check command run by a pre-commit hook. The agent plans five or six phases with checkbox success criteria and waits for approval, then builds phase by phase. Bench adds a CONTROLS document that lists every check, and stricter checks.
- Strengths: light, readable and tool-free; success criteria an agent can verify; checks that can't quietly be bypassed.
- Weaknesses for us: built for course projects, so there's no tracker, decision records, evals or delivery step.

**Write our own from scratch.** This gives full control, but it would ignore what already works.

## Decision

MetaBlue uses its own lightweight lifecycle ([PROCESS.md](../PROCESS.md)). It is plain Markdown documents plus GitHub, with no special tool to install. It borrows deliberately:

- From **Spec Kit**: the constitution idea (our `AGENTS.md`), and the separation of spec (what and why) from plan (how) from tasks.
- From **the course practice**: the small fixed set of docs (SPEC, PLAN, STATUS, TECH_STACK), phases with checkbox success criteria approved before building, one check command run on every commit, a CONTROLS document, and the rule never to weaken a check.
- **Our own additions:** an eval stage for AI features, GitHub Issues and Projects as the task list ([ADR 0003](0003-github-issues-and-projects-as-tracker.md)), decision records, delivery briefs and effort tracking.

## Consequences

- One process for every MetaBlue project, readable by anyone, and usable with any coding agent.
- Nothing to install beyond the normal tools, and nothing that breaks when an outside tool changes.
- We have to keep the process up to date ourselves. The handbook's changelog and stage 7 ("Learn") in PROCESS.md are where that happens.
- If a project grows enough that per-feature spec files would help, Spec Kit's layout is a known option to adopt later. That would get a new ADR.
