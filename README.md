# MetaBlue handbook

How MetaBlue projects are planned, built and checked. MetaBlue builds free, open-source tools for library technical services, made by a maintainer working with AI coding agents. Every MetaBlue project follows this handbook.

**Start here:** [ADLC.md](ADLC.md), a short, plain-language summary of the approach.

| Document | What it covers |
|---|---|
| [ADLC.md](ADLC.md) | The approach in brief |
| [PROCESS.md](PROCESS.md) | The stages from spec to release, their gates, and who does what |
| [CONTROLS.md](CONTROLS.md) | The automatic checks every project runs, and the problem each prevents |
| [STANDARDS.md](STANDARDS.md) | How code, tests, writing and commits should look |
| [AI_SYSTEMS.md](AI_SYSTEMS.md) | How AI features are designed, tested and evaluated |
| [TRACKER.md](TRACKER.md) | How work is tracked in GitHub Issues and Projects |
| [templates/project/](templates/project/) | The files a new project starts with |
| [adr/](adr/) | Why the handbook is the way it is |
| [CHANGELOG.md](CHANGELOG.md) | How the handbook has changed |

## Projects that follow it

- MetaBlue Cataloging Assistant (`metablue-org/cataloging-assistant`, private until its first release): drafts MARC 21 records with linked headings for catalogers to review.
- [MetaBlue Vocabulary](https://github.com/metablue-org/vocabulary): a local, searchable copy of library subject vocabularies and classification.

## Changing the handbook

The handbook evolves. Propose a change with a pull request that says what problem it solves. Changes that affect every project, such as a new check or a new stage, get a decision record in [adr/](adr/). The handbook runs its own checks: `uv run pre-commit run --all-files`.

## License

[Apache License 2.0](LICENSE).
