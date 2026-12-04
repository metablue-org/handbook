# Changelog

How the handbook has changed. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Changed
- Coding agents may merge a pull request when the owner asks, after the owner's review and once checks are green. The owner still reviews every pull request and approves every merge. Previously only the owner could merge.
- The build stage now says plainly that a pull request updates STATUS, PLAN and CHANGELOG itself, rather than after it merges.
- Issue titles start with a project code in square brackets (`[HB]`, `[CA]`, `[VOC]`), listed in TRACKER. Issue templates fill in the code and add the issue to the board.
- The board has four views sorted by priority (All, Board, Plan, Ready); Plan is a table grouped by phase rather than a roadmap. TRACKER lists the workflows that keep Status current.

## [0.1.0] - 2026-12-01

### Added
- First version: the plain-language summary (ADLC), process, controls, standards, AI systems guidance and tracker guide.
- Decision records 1 to 5: recording decisions, our own lifecycle borrowing from Spec Kit and the AI FDE course, GitHub Issues and Projects as the tracker, pre-commit running the same checks locally and in CI, and tracing through OpenTelemetry with Langfuse as the default tool.
- Tracing rules for agents in AI_SYSTEMS: what each trace records, when it's required, and how item text stays private.
- Project template with docs, checks, CI and issue templates, tested by adopting it in the Cataloging Assistant.
- `scripts/setup_tracker.py` to set up shared labels, phase milestones and the board.
