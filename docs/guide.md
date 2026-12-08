# Guide: building with Hechent

A short walkthrough of the older rulebook skills (`assess`, `grill`, `verify`). Prefer the lever and loop tools in the [README](../README.md) for new work. Those rulebook skills are frozen and starved ([ADR 0005](adr/0005-levers-over-rulebooks.md)).

## Set up

1. Claude Code: link [`skills/`](../skills/) into `.claude/skills/` (or `~/.claude/skills/`). Grok Build: run [`adapters/grok-build/install.sh`](../adapters/grok-build/install.sh), then reload.
2. Optional for the rulebook arm only: paste [`templates/agents-snippet.md`](../templates/agents-snippet.md) into the project's `AGENTS.md`. Lever tools need no pointer; invoke them by name (`/restate`, `/run-ticket`, …).

## The rulebook path (starved)

1. **`assess`** — before the first edit: planning path (one-shot / grill / wayfinder) and verification level (Light / Standard / Strict).
2. **`grill`** — only the decisions that belong to the human, fewest questions, each with a recommendation.
3. Implement.
4. **`verify`** — read-only; reports what ran and what did not. Does not decide Done; the human does.

For the full procedure, read each skill's `SKILL.md`. For the current product shape, read the README and [ARCHITECTURE.md](../ARCHITECTURE.md).

## Docket

Docket is archived ([ADR 0006](adr/0006-docket-dissolves-on-redundancy.md)). Hechent does not attach Tickets, gates, or Done.
