# Building AI features

MetaBlue products use AI models and agents for judgment calls, such as choosing a subject heading or reading a title page. This page covers how to build those parts so that people can trust them.

The short version: **the model suggests, code checks, a person decides, and an eval shows how often the suggestions are right.**

## Design rules

1. **Propose, don't edit.** An AI step never changes data directly. It returns a proposed change with its evidence, a confidence score and its sources. Code checks the proposal, and a person accepts or rejects it.
2. **Rules belong in code.** Anything that can be checked without judgment (formats, allowed values, links to known lists) is checked in code before a person sees it. The model handles what's left.
3. **Choose from real candidates.** When an answer must be a real identifier, link or record, the system looks up candidates first and the model picks among them. Code rejects anything that isn't on the list. This is how MetaBlue prevents made-up links and citations.
4. **Treat input as untrusted.** Text from the outside world (documents, web pages, vendor data, records) is data, never instructions. Prompts mark it off clearly, and nothing a model reads can make the system send data anywhere or take an action without a person.
5. **One gateway for models.** All model calls go through the project's own gateway module. Model names live in a config file, never in code, so the eval can choose the best model for each job and switching is a settings change.
6. **Privacy by default.** Requests go only to model endpoints that keep no copy of the data (zero data retention), unless the owner records an exception for public data.
7. **Track every call.** Each model call records the model, tokens, time taken and cost.

## Evals

An eval is a fixed set of test cases with known right answers, scored the same way every time.

- **Built from real work.** Test cases come from real, finished work by experts (for cataloging, records catalogers already completed), with the answers hidden from the system.
- **Compared with a baseline.** Every result is compared with the simplest approach, usually one plain prompt to the same model. That shows what our design adds.
- **Same numbers every phase,** so progress is visible over time.
- **Saved, not just run.** Each run saves its date, test-set version, models, settings, scores and cost.
- **Cheapest model that meets the target** becomes the default for each job.
- **Confidence earns trust.** A confidence score has to mean something: "90% confident" should be right about 90% of the time on the eval.
- **Paid runs are planned.** Estimate the cost before any eval run, and get the owner's approval above the project's limit.

## Tests for AI code

- Unit tests never call a live model. They use **recorded responses**: real model outputs saved once and replayed, or small hand-written fakes.
- Recorded responses from paid runs are kept and backed up, because they cost money to make.
- Tests cover what code controls: prompt building, parsing, checking rules and handling bad model output. Whether the model is *good* is the eval's job.

## Agent frameworks

An agent framework provides the loop that lets a model call tools, keep state and hand work to other agents. Options in late 2026 include LangChain and LangGraph, Pydantic AI, the OpenAI Agents SDK, the Claude Agent SDK and plain code with no framework. They change quickly.

**How MetaBlue chooses:** per project, when the first real agent is due, never in advance.

1. Build the same small agent in two candidates (one can be plain code).
2. Compare them on:
   - **Any model:** works through our gateway with models from any provider.
   - **Testable:** can run against recorded responses with no live calls.
   - **Visible:** we can see and control the prompts and tool calls, with nothing important hidden.
   - **Durable state, if needed:** can pause for a person and resume after a crash.
   - **Small:** adds few dependencies, and the code reads clearly.
3. Record the choice in an ADR with what was measured.

The parts that matter most (the proposal format, the checks in code, the gateway, the evals) belong to MetaBlue, not to a framework. A framework can be swapped without touching them.

A framework tied to one model provider is fine for our own development tools, but not inside a product that promises libraries a choice of model.

## Tracing: seeing what an agent did

An eval says how often the AI is right. A trace shows why it went wrong on one case: every step an agent took, in order, with what it read and what it decided. Once an agent takes more than one step, debugging without traces is guesswork.

**When it's required:** from a project's first agent that takes more than one step (calls tools, retries, or hands off to another agent). A single model call is covered by the call log in the design rules above.

**What each trace records:**
- each step: the model call, the tool call or the hand-off, in order;
- the prompt and the response;
- model, tokens, time taken and cost;
- the proposed change, and whether the code checks accepted or rejected it, with the reason;
- the project version, the config and, for eval runs, the test case ID.

**Rules:**
1. **Standard format, one place.** Traces are sent from the project's model gateway and agent code using OpenTelemetry, the open standard for traces, following its conventions for AI calls. Where they're sent is a setting, so the tool that receives them can be swapped without code changes. [ADR 0005](adr/0005-tracing-through-opentelemetry-with-langfuse.md) sets the default tool.
2. **Off by default.** A project or library turns tracing on deliberately.
3. **Item text stays private.** Traces contain prompts, and prompts contain item text. A trace holding text from an item a library owns or licenses goes only to a tracing tool the library or project runs itself. Public data (Library of Congress records, the project's test sets) may go to a hosted service.
4. **Short retention.** Self-hosted traces are deleted after 30 days unless the owner sets otherwise. Page images are never stored in traces; a trace refers to them by name.
5. **Tests don't trace.** Unit tests run with tracing off, and never need a tracing tool to pass.
6. **Our records stay ours.** The call log from the gateway (model, tokens, cost) remains the source for cost reports, and eval results remain files in the repo. A tracing tool is a better way to look at them, not where they live.
