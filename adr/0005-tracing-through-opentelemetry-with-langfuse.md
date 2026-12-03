# 5. Tracing through OpenTelemetry, with Langfuse as the default tool

Date: 2026-12-02
Status: Accepted. The choice of tool is confirmed or revised during each project's agent-framework spike.

## Context

MetaBlue projects will run agents that take many steps: searching, calling tools, proposing changes and having them checked. When one goes wrong, we need to see every step it took. [AI_SYSTEMS.md](../AI_SYSTEMS.md) sets out what a trace records and the privacy rules. This record chooses how traces are sent and which tool receives them.

Two constraints shape the choice:

- **Privacy.** Traces contain prompts, and prompts contain text from items libraries own or license. That text may only go to a tool the library or project runs itself.
- **Small setups.** The project is built on one laptop, and the products are meant to be easy for a cataloging department to run without IT.

Options considered (facts checked on 2026-12-02 from each project's own site and repository):

| Option | License | Running it yourself | Hosted option | Standard trace format (OpenTelemetry) |
|---|---|---|---|---|
| [Langfuse](https://langfuse.com/self-hosting) | MIT, with a few enterprise features under a separate license | Seven services (web, worker, Postgres, ClickHouse, Redis, blob storage, gateway). Its Docker Compose setup is described as for local use and testing, and needs at least 4 cores, 16 GiB of memory and 100 GiB of disk; production means Kubernetes or a cloud guide | Free tier of 50,000 units a month, 30 days of access, US, EU or Japan region | Accepts it, and aims to follow the conventions for AI calls |
| [Arize Phoenix](https://arize.com/docs/phoenix/self-hosting) | Elastic License 2.0: free to self-host with no feature limits, but not an open-source license | One command (`pip install arize-phoenix`, then `phoenix serve`), or Docker, Kubernetes and cloud guides | No free hosted tier for Phoenix itself; the hosted product is Arize's paid platform | Accepts it, using its own OpenInference conventions |
| LangSmith | Commercial | Enterprise plans only | Yes | Partly. Tied to the LangChain family |
| Our own logs only | Ours | Nothing to run | No | Not needed |

Both Langfuse and Phoenix also offer test sets, experiment tracking, model-graded evals and prompt versioning.

## Decision

1. **The standard is fixed; the tool is a setting.** Projects send traces in the OpenTelemetry format, following its conventions for AI calls, from the model gateway and agent code. The address they're sent to comes from configuration. No project code imports a tracing tool's own library for core features.
2. **Langfuse is the default tool.** It has an MIT license, accepts the standard format directly, and is widely used. Its free hosted tier is used during development for **public data only**: Library of Congress records, test sets and eval runs.
3. **Item text never goes to a hosted service.** For work with real item text, traces go to a self-hosted tool. On a laptop that's Phoenix run locally, because self-hosted Langfuse is too heavy for one machine. On a server, a library can choose either.
4. **Our own records come first.** The gateway's call log stays the source for cost reports, and eval results stay as files in the repo. The tracing tool is for looking, not for keeping.

## Consequences

- Switching tools is a configuration change, so this choice is cheap to revisit.
- During development we use two tools: Langfuse hosted for public data and Phoenix locally for item text. That's more to explain than one tool, but it's the only way to keep both privacy and a light setup.
- **To check during the first agent-framework spike:**
  - how well Phoenix displays traces that use the standard conventions rather than its own;
  - whether Langfuse's lighter local option (in beta) is ready to replace Phoenix for local use.
  If either changes the picture, a new record replaces this one.
- Libraries that turn tracing on need to run a tracing tool. The product docs must say so plainly and keep tracing off by default.
- Creating the Langfuse account for development is the owner's step, and its keys go in `.env`, never in the repo.
