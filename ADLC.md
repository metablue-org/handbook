# The MetaBlue approach to building software with AI agents

*A plain-language summary. Version 0.1, December 2026. This is a living document: it changes as we learn, and the [changelog](CHANGELOG.md) records each change.*

## In one paragraph

MetaBlue tools are built by one person working with AI coding agents. The agents write most of the plans, code, tests and documents; the person decides what to build, approves each plan and reviews every change before it's accepted. Every MetaBlue project follows the same path, from a written spec to a phased plan to small tracked tasks, with automatic checks on every change. Any part of a product where AI makes a judgment has to prove it is good enough with an evaluation before it ships. Nothing depends on memory or good intentions: each step leaves a written record that anyone can follow.

## Why have a fixed approach

- **AI agents are fast, but they drift.** Without a written spec, a plan and firm rules, they build plausible things that weren't asked for. Written documents keep them on course.
- **Speed needs guardrails.** Automatic checks catch the mistakes fast work makes, before they reach the shared code.
- **One way for every tool.** Anyone who learns one MetaBlue project can find their way around the next.
- **Trust has to be shown.** Libraries will only rely on AI suggestions if we can show how often they're right. That means measuring, not claiming.

## The path every project follows

```mermaid
flowchart LR
    A[Spec<br/>what and why] --> B[Plan<br/>phases with<br/>success criteria]
    B --> C[Issues<br/>small tracked<br/>tasks]
    C --> D[Build<br/>one task, one<br/>pull request]
    D --> E[Evaluate<br/>AI features<br/>prove themselves]
    E --> F[Deliver<br/>release, brief,<br/>demo]
    F --> G[Learn<br/>improve the<br/>process]
    G -.-> A
```

1. **Spec.** A short document says what the product is for, who it serves, what it must never do and how success will be measured. The person approves it.
2. **Plan.** The work is split into phases. Each phase ends with something a user can try, and has success criteria anyone can check: "an evaluation on 200 records shows zero made-up links", not "links are good". The agent drafts the plan; the person approves it. Big technical choices are written up as short decision records.
3. **Issues.** Each phase becomes a set of small tasks on a shared GitHub board, much like a Linear or Jira board. Each task says why it matters and what "done" looks like.
4. **Build.** One task at a time: a branch, tests, the change, automatic checks, a pull request written in plain language, a review and a merge. Every change can be traced from the plan to the task to the code.
5. **Evaluate.** Wherever AI makes a judgment, such as choosing a subject heading, an evaluation tests it against real expert work, and compares it with the simplest possible approach. Tests show the code works; evaluations show the AI part is good enough.
6. **Deliver.** A phase is done only when every success criterion is ticked. Then comes a release, a one-to-two-page brief for non-developers, a record of what it cost and a demo.
7. **Learn.** What slowed us down or went wrong becomes a rule, so it doesn't happen twice.

## The documents every project keeps

| Document | Answers |
|---|---|
| Rules for agents (`AGENTS.md`) | What must every change respect? |
| Spec | What are we building, and for whom? |
| Plan | In what order, and how do we know each phase is done? |
| Status | What works today? |
| Tech stack | What do we build it with? |
| Decision records | Why did we choose this? |
| Delivery briefs | What did each phase deliver, in plain words? |

## Automatic checks

The same checks run on the developer's computer before every commit and again on GitHub for every change. They cover consistent formatting, common bugs, mismatched data types, accidentally committed passwords or keys, known security holes in outside packages, and tests that must cover at least 80% of the code. Each check is listed with the problem it prevents. The rules forbid switching a check off or loosening it to make a failure go away.

## How we build the AI parts

- **The AI suggests; code checks; a person decides.** AI never changes data directly. It proposes a change with its evidence, code checks it against every rule that can be checked without judgment, and a person accepts or rejects it.
- **No made-up answers.** When an answer must be real (a Library of Congress link, a cited source), the system looks up real candidates first, and the AI can only choose among them.
- **Outside text is data, not instructions.** Text from documents and websites can't tell the system what to do.
- **Any model, private by default.** Models are swappable through one settings file, and by default data goes only to services that keep no copy of it.
- **Every AI call is counted:** which model, how much text, how long it took, what it cost.
- **Every agent step can be replayed.** Agents that take several steps leave a trace of each one, so a wrong answer can be followed back to where it went wrong. Traces holding a library's item text stay on equipment the library or project runs.
- **Agent frameworks are chosen by testing.** We build the same small agent two ways, compare them, and write down the choice.

## Where it came from

The approach borrows the spec-then-plan-then-tasks idea from GitHub's Spec Kit, and the small set of documents, verifiable phase criteria and strict checks from the practice taught in Ed Donner's AI FDE course. The tracking, evaluations, decision records and delivery briefs are MetaBlue's own additions. [Decision record 2](adr/0002-own-lifecycle-borrowing-from-spec-kit.md) explains the choice.

## Learn more

- [PROCESS.md](PROCESS.md): every stage, gate and rule in full
- [CONTROLS.md](CONTROLS.md): each automatic check and the problem it prevents
- [AI_SYSTEMS.md](AI_SYSTEMS.md): how AI features are designed, tested and evaluated
- [TRACKER.md](TRACKER.md): how tasks are tracked
- [STANDARDS.md](STANDARDS.md): how code, tests and writing should look
