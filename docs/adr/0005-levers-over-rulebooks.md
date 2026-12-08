# 0005: Levers over rulebooks

**Status:** Accepted, 2026-12-06. Supersedes the opening of `PHILOSOPHY.md` ("You don't need a software factory"), the "skills route into each other" default in `docs/skill-authoring.md`, and, in part, the "no runtime" non-goal in `ARCHITECTURE.md`.

## Context

Hechent so far is a process written as prose: `assess`, `grill`, and `verify` route every task through planning and verification steps. The evals behind them show two things.

- Without any skill, the model already looks facts up instead of asking, investigates before acting, disproves false premises, stops before irreversible deletes, one-shots mechanical work, and drafts good Docket Tickets ([evals/assess/RESULTS.md](../../evals/assess/RESULTS.md), Run 1). The skills closed narrow gaps, almost all about decisions, not coding.
- The process has a standing cost: even a one-word fix costs 1.35× the no-skill baseline.

Each model generation closes more of those gaps, so procedural prose loses value with every release. What gains value is the environment the agent works in: a script that drives the real app, fast tests, types, lints, property tests. Those help every model, and help a stronger model more. Generation is cheap; checking is the bottleneck. The human is the other bottleneck, at two points: stating intent going in, and trusting the result coming out.

## Decision

1. **Hechent builds levers.** Its main skills leave code behind in the target repo (verifiers, checks, tests), not instructions an agent rereads on every task.
2. **Three groups of skills:** intent (help the human say what they want), levers (build and maintain the repo's checks), and loop (run a ticket to a diff plus a re-runnable proof). The inventory is in [ARCHITECTURE.md](../../ARCHITECTURE.md).
3. **New skills are user-invoked by default.** A skill costs context only when someone reaches for it. A skill is model-invoked only when an eval shows that invocation by the model changes an outcome.
4. **Every skill expires.** Each ships with an eval and a cut rule written before its first run, enforced by `scripts/check.py`. It is re-run when the model changes and deleted when it stops beating the no-skill arm.
5. **The existing skills go on trial.** ~~`assess`, `grill`, and `verify` stay, frozen, as the rulebook arm of a head-to-head race against levers.~~ **Superseded by [ADR 0007](0007-delete-rulebook-skills.md):** those skills are deleted; the deferred race is abandoned as written.
6. **A thin ticket runner is in scope** (the loop group). It runs inside a harness; it is not a daemon or service. Independent Ticket/Done trust is not Hechent's job ([ADR 0006](0006-docket-dissolves-on-redundancy.md)).

## Why

- A lever's value rises with model capability; a rulebook's falls.
- A check is re-runnable by a reviewer. A procedure the agent claims to have followed is rung 1 of the evidence ladder.
- User-invoked skills remove the per-task overhead that model-invoked routing pays on every request.

## Consequences

- "Complexity needs an observed failure" changes for new skills: a new skill may enter as a hypothesis, but only with a pre-registered eval and cut rule, and it is deleted if it fails.
- The planned skills `wayfinder`, `to-tickets`, `implement`, and `ship` are dropped. No eval has shown the model needs help coding; the measured gaps were decisions and proof.
- If the race shows the rulebook arm beats levers, this ADR is superseded and the old direction resumes.

## Alternatives rejected

- **Delete the existing skills now.** Destroys the control for the race and throws away measured gains before anything replaces them.
- **Keep extending the process** (wayfinder, implement, ship). Adds prose whose value falls with each model.
- **A standalone runner service.** A runner inside the harness is enough until a measured bottleneck says otherwise.

## Amendment (2026-12-07)

**Starve the rulebook; defer the race.** Treat judgment skills (`assess`, `grill`, `verify`) as temporary patches for current models: frozen, not extended, not taught as the path forward. Hechent's time goes to levers and the loop. The race stays built with its pre-registered prune rules; it is not scheduled. Deletion still requires those rules (or a later cut), not belief alone. Decision 5 above is unchanged except for timing: the trial continues without a run date.

## Amendment (2026-12-07, later)

**Delete the rulebook skills.** Decision 5 and the starve/defer amendment above are superseded by [ADR 0007](0007-delete-rulebook-skills.md). `assess`, `grill`, and `verify` are removed from the live skill set; eval history and the abandoned race stay on disk.
