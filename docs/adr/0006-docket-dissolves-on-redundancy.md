# 0006: Docket dissolved; Hechent is the only product

**Status:** Accepted and enacted, 2026-12-07. Supersedes [ADR 0004](0004-docket-separate-optional-trust-layer.md). Docket is archived: https://github.com/victornasar/docket

## Context

Deterministic foundations and Hechent's levers + loop are the lasting bet. Docket's Ticket / gates / Done layer was optional ceremony. With no race target and a forward-looking investment choice, maintaining two products split focus from the environment agents work in.

## Decision

1. **Hechent only.** All forward work is levers and the loop.
2. **Docket is dissolved.** The GitHub repository is archived. Hechent no longer ships a Docket handoff, `check_docket.py`, or Docket branches in skills.
3. **Do not absorb Ticket / gates / Done into Hechent.** That ceremony is gone, not relocated.
4. **No new metaphor.** Keep levers, proof, evidence ladder, and cut rules.

## Why

- The lasting trust is codebase constraints and re-runnable proof, not a second product's Done state.
- Starving Docket without deleting the integration left dead paths in skills and `run-ticket` (same failure mode later cut the rulebook skills in [ADR 0007](0007-delete-rulebook-skills.md)).
- Absorbing gates would couple judge and judged.

## Consequences

- `DOCKET-INTEGRATION.md`, `scripts/check_docket.py`, and `skills/verify/docket.md` are removed.
- Historical eval runs that used Docket stay as history; they are not a live contract.
- Attaching a local Docket copy to a project is unsupported by Hechent.

## Alternatives rejected

- **Keep the handoff "just in case."** Dead code agents still follow.
- **Port Ticket / gates / Done into Hechent.** Third product under a new name.
- **Delete the GitHub repo without archiving.** Archive preserves history; delete is unnecessary.
