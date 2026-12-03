# Standards

How MetaBlue code, tests and writing should look. The checks in [CONTROLS.md](CONTROLS.md) enforce what a tool can check; this page covers the rest, and reviews hold changes to it.

## Code

- **Keep it simple.** Write the plainest code that meets the need. Don't build for cases nobody has asked for.
- **Small pieces.** A function does one thing. If a file passes about 500 lines or a function about 50, look for a natural split.
- **Typed.** Every function has type hints, and strict type checking passes without blanket ignores.
- **Rules in code.** Anything that can be checked without judgment is checked in code, not by a model.
- **No defensive clutter.** Validate data where it enters the system, then trust it. Don't wrap every call in `try`.
- **Comments explain why, not what.** A comment earns its place by saying something the code can't.
- **Python through uv.** Run tools as `uv run <tool>`. Add packages with `uv add`, and ask the owner before adding one.
- **Works on Windows.** Scripts are Python or `uv run` commands, not shell scripts that need bash.
- **No emojis** in code, docs, commits or user interface text.

## Tests

- **Every change has tests.** A bug fix starts with a test that fails without the fix.
- **Test behavior, not internals.** Tests describe what the code should do, so they survive a rewrite.
- **No live services.** Model calls, web APIs and outside databases are replaced with recorded responses or small fakes kept in `tests/fixtures/`.
- **Fixtures are small and explained.** A fixture folder has a README saying where its data came from and under what license.
- **Fast by default.** The full suite should run in under a minute so it can run on every commit. Slow tests are marked and run in CI.

## Writing

Most people who read MetaBlue documents aren't developers. Write for them.

- **Plain language.** Short sentences, common words. Explain a term the first time it appears, or don't use it.
- **Lead with the point.** The first sentence of a document or section says the answer or decision.
- **Specifics, not adjectives.** "Search takes 0.2 seconds" beats "search is fast".
- **Honest status.** Say what works, what doesn't and what wasn't tested.
- **Sources.** Facts from outside the project carry a link and the date they were checked.

## Commits and pull requests

- **One change per pull request,** linked to its issue with `Closes #<number>`.
- **Commit messages** start with a short summary line in the imperative ("Add FAST search"), then a few lines on why.
- **Pull request description:** what changed, why it matters to users, how it was tested.
- **Branches:** `feat/<name>`, `fix/<name>`, `docs/<name>`, `chore/<name>`.
- **Work attributed to AI agents** carries a `Co-Authored-By` line naming the model.

## Public repos before a first release

MetaBlue works in the open, so most repos are public long before they're ready to use. Make that obvious:

- A notice at the top of the README: "Pre-alpha: in active development, not ready for use", with a link to `docs/STATUS.md`.
- The repo description starts with "Work in progress:", and the repo has the `work-in-progress` topic.
- Version numbers stay at 0.0.x, and there are no GitHub releases until the first phase is delivered.
- Before a private repo becomes public, scan its whole history for keys, personal data and private notes.
- Turn on secret scanning with push protection, Dependabot alerts, private vulnerability reporting and branch protection for `main`.

## Data and secrets

- Never commit `.env` files, keys, tokens, personal data or downloaded data sets.
- Large or licensed data lives outside the repo, with a script that rebuilds it.
- Every outside data source is listed with its license.
