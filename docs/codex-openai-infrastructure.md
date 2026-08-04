# Codex and OpenAI Infrastructure

This collection separates reusable business guidance from authenticated tools and application runtime code. The separation keeps every role plugin useful on its own, while allowing organizations to add approved data sources and actions.

## Architecture

| Layer | Purpose | Use in this collection |
|---|---|---|
| `SKILL.md` | Reusable workflow, decision rules, templates, and output requirements | Each business capability is one focused skill |
| Codex plugin | Installable package of related skills | Fourteen role plugins under `plugins/` |
| App connector or MCP server | Live data, authentication, authorization, and external actions | Optional; tool-dependent skills discover available capabilities at runtime |
| `codex exec` | Non-interactive local and CI execution using Codex authentication | MCP evaluation harness in the engineering plugin |
| Responses API | Programmatic model and tool workflows inside a separate application | Optional integration maintained by downstream applications |
| Agents SDK | Handoffs, orchestration, tracing, and multi-agent application logic | Optional when a workflow genuinely needs multiple agents |

OpenAI's guidance describes the same boundary: [skills provide reusable workflow instructions](https://developers.openai.com/plugins/build/skills), while [MCP servers provide live tools and controlled actions](https://developers.openai.com/plugins/concepts/mcp-server).

## Codex-Native Use

Install only the role plugins needed for the current work. A smaller active set gives Codex clearer skill choices than loading the entire collection into one global directory.

Invoke a skill explicitly when deterministic selection matters:

```text
Use $dcf-model to value this Indonesian infrastructure company.
```

Use `AGENTS.md` only for durable repository instructions such as conventions, commands, and verification requirements. Mutable workplace context belongs in `.codex-memory/` and should normally remain untracked.

## MCP and Connector Contract

Tool-dependent skills follow these rules:

1. Check which app or MCP tools are actually available in the current session.
2. Select tools by their documented capability and description.
3. Never invent a namespaced tool identifier.
4. Prefer read-only discovery before write actions.
5. Preview material external changes and obtain confirmation immediately before executing them.
6. Let the connector or MCP server enforce authentication and authorization.
7. Keep secrets in the connector, Codex configuration, or a local ignored environment file—never in a skill or plugin manifest.

The Apollo-oriented sales skills are therefore portable: they can use an approved Apollo connector when present and fall back to a manual research or CSV workflow when it is absent.

## Local and CI Evaluation

The MCP builder's evaluator uses [`codex exec`](https://learn.chatgpt.com/docs/non-interactive-mode) with an ephemeral session, read-only sandbox, JSONL events, and a structured output schema. It reuses the developer's normal Codex authentication and configured MCP servers.

```bash
codex mcp add my-server -- python my_mcp_server.py
python plugins/indonesia-it-engineering/skills/mcp-builder/scripts/evaluation.py \
  -o evaluation-report.md \
  plugins/indonesia-it-engineering/skills/mcp-builder/scripts/example_evaluation.xml
```

Do not place service tokens in evaluation files or committed command examples. Configure the MCP server through the approved local environment or its authentication flow.

## Optional Responses API Adaptation

Applications that need programmatic execution can use the [Responses API](https://platform.openai.com/docs/api-reference/responses). Keep that application outside the skill package and load only the selected skill's instructions for a request. Do not concatenate all 166 skills into one prompt.

A downstream runtime should:

1. Resolve the requested plugin and skill from trusted local files.
2. Read the selected `SKILL.md` and any references it explicitly requires.
3. Add organization, user, and jurisdiction context at runtime.
4. Expose only approved tools with narrow schemas and clear side-effect annotations.
5. Request structured output when another system will consume the result.
6. Record evals for routing, output quality, unsupported assumptions, and safe tool use.

Store API credentials only in the downstream application's secret manager or ignored local environment. This public repository intentionally contains no API client, API key, or secret-bearing configuration.

## When to Use the Agents SDK

Use the [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) only when the application benefits from explicit orchestration, handoffs, sessions, guardrails, or tracing. A single Responses API workflow is simpler for most one-skill tasks.

Suggested boundaries for a larger deployment:

- A routing agent selects one role plugin and one skill.
- A domain agent follows that skill and uses only its approved tools.
- A review agent checks citations, assumptions, safety, and Indonesian localization when risk justifies the extra pass.
- The application—not the skill—owns identity, tenancy, audit logs, retention, rate limits, and human approvals.

## Indonesia Context

Indonesia remains the default only when the user has not provided another jurisdiction. Runtime applications should pass explicit context for language, currency, time zone, audience, reporting standard, and legal jurisdiction. Current legal, tax, regulatory, market, and public-sector claims must be verified against authoritative sources at execution time.
