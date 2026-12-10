# Guide: building with Hechent

Prefer the lever and loop tools in the [README](../README.md). The old rulebook skills (`assess`, `grill`, `verify`) are deleted ([ADR 0007](adr/0007-delete-rulebook-skills.md)).

## Set up

1. Claude Code: link [`skills/`](../skills/) into `.claude/skills/` (or `~/.claude/skills/`). Grok Build: run [`adapters/grok-build/install.sh`](../adapters/grok-build/install.sh), then reload.
2. Optional: paste [`templates/agents-snippet.md`](../templates/agents-snippet.md) into the project's `AGENTS.md`. Lever and loop tools need no pointer beyond that; invoke them by name (`/restate`, `/run-ticket`, …).

## The loop

1. **`restate`** when the goal is fuzzy — grounded brief and a ready prompt.
2. **Tier-1 levers** when the wrong code is still easy to write: `harden-boundaries`, `ban-patterns`, `shape-types`, `single-path`, `make-idempotent`, `delete-dead`, `isolate-state`, `shrink-surface`, `one-owner`. Then **`make-verifier`** (once) and **`maintain-verifier`** so the repo has a re-runnable proof command. Use **`blast-radius`** when a small or shared-surface diff needs one proven safety fact. Use **`make-formal-verifier`** / **`maintain-formal-verifier`** where races or invariants outrun tests.
3. **`run-ticket`** — ticket in; branch plus proof out, with its own `proof-review` loop.
4. You accept or reject on the proof artifacts.

For reversible choices that are yours, use **`arena`**; for one UI question, **`prototype`** sketches throwaway variants on one sheet. To stop re-checking unchanged screens, **`make-visual-baseline`**. For attacks that must be proven by a run, use **`interrogate`**. After a long turn in chat, **`catch-up`**; across branches and PRs, **`recall`**. For a multi-phase run you will review later, **`show-work`** (optional trail, not a gate). To drain an approved ticket queue while away, **`unattended-run`** (harness supplies the wake-ups; no merge to default unless you pre-authorized it).

## Docket

Docket is archived ([ADR 0006](adr/0006-docket-dissolves-on-redundancy.md)). Hechent does not attach Tickets, gates, or Done.
