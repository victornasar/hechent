# Skill map

Use this table when the user needs a skill for a situation. Read that skill's `SKILL.md` before you recommend it. Public copies: `https://github.com/victornasar/hechent/blob/main/skills/<name>/SKILL.md`.

| The user wants to | Skill |
|---|---|
| Do a ticket with proof | `run-ticket` |
| Sharpen a fuzzy goal into a ready prompt | `restate` |
| Attack a plan or diff; keep only findings proven by a run | `interrogate` |
| Compare working alternatives and pick by looking | `arena` |
| See throwaway options for a layout or interaction before building | `prototype` |
| Catch up on this chat since their last message; what waits on them | `catch-up` |
| Leave a decision trail for a long/unattended run | `show-work` |
| Keep shipping an approved ticket queue while away (overnight / auto) | `unattended-run` |
| Lock layer/folder import boundaries as CI checks | `harden-boundaries` |
| Ban escape-hatch APIs/workarounds; delete justifying comments | `ban-patterns` |
| Make illegal domain states unrepresentable at a boundary | `shape-types` |
| Finish an API migration; one path only; ban the legacy | `single-path` |
| Make a command safe to re-run after crash or retry | `make-idempotent` |
| Delete dead surfaces agents still copy | `delete-dead` |
| Stop concurrent writers sharing one file/key/branch | `isolate-state` |
| Collapse live wrappers and over-wide exports | `shrink-surface` |
| One write owner for a state concept | `one-owner` |
| Leave a one-command verifier that drives the real app | `make-verifier` |
| Bring that verifier and feature map back in line | `maintain-verifier` |
| Stop re-checking unchanged screens; fail on unintended visual change | `make-visual-baseline` |
| Formally check a race, invariant, or other property tests miss | `make-formal-verifier` |
| Re-sync an existing formal check after the covered code moved | `maintain-formal-verifier` |
| Show formal results as Mermaid and plain bug paths | `statechart` |
| Prove what else a small/risky diff could break (run real code) | `blast-radius` |
| Turn fixed bugs into regression tests | `bugs-to-tests` |
| Turn written rules into checks and cut the prose | `prose-to-checks` |
| Re-run proof and break the change in a fresh context | `proof-review` |
| Turn this session's mistakes into checks | `reflect` |
| Stop recurring agent mistakes across the repo | `correct` |
| Catch up on unfinished work from git and PRs | `recall` |
| Find their way around Hechent | `hechent-help` |

Close calls:

- `restate` clarifies intent and stops. `run-ticket` builds and proves.
- `catch-up` is this chat since their last message. `recall` is branches, worktrees, and PRs across time.
- `show-work` leaves an optional decision log; it is not a gate or Done state.
- `unattended-run` drains a frozen queue via `run-ticket`; it does not invent scope or merge to default. Harness cron/Automations wake it; Hechent does not own the clock.
- `make-verifier` is runtime against the real app. `make-formal-verifier` is model/proof/SMT. Prefer `bugs-to-tests` property tests when a past bug class is enough. `maintain-formal-verifier` keeps an existing formal check honest; do not rebuild with `make-formal-verifier`.
- `blast-radius` proves one safety fact for a change by running code. `proof-review` re-runs an existing proof suite in a fresh context.
- `reflect` is this session. `correct` is recurring across the repo; it may invoke tier-1 levers.
- `statechart` presents formal results; it does not replace the formal check.
- `proof-review` is usually started by `run-ticket`. Invoke it alone when reviewing an existing branch and proof.
- `interrogate` attacks with proven findings. `arena` builds working alternatives for the human to pick. `prototype` sketches throwaway variants in a scratch folder for one design question; the choice then goes to `run-ticket`.
- `make-verifier` checks behavior. `make-visual-baseline` checks that screens look as accepted; it does not judge whether a design is good.
- `harden-boundaries` is import/layer direction. `ban-patterns` is a specific API or workaround class. `shape-types` is the domain value at a boundary. `prose-to-checks` audits existing agent prose into checks.
- `single-path` migrates a live dual API. `delete-dead` removes unused surfaces. `shrink-surface` shrinks live indirection. `make-idempotent` hardens retry/crash for one operation.
- `isolate-state` splits shared files between concurrent writers. `one-owner` routes domain writes through one module. `shape-types` locks value shapes at a boundary.

Not in Hechent:

- No `assess`, `grill`, or `verify` (deleted under ADR 0007). Use `restate` / `arena` for intent and levers plus `run-ticket` / `proof-review` for proof.
- No `poteto-mode`, playbooks, or principle skills. Principles live in `PHILOSOPHY.md`.
- No Docket Ticket / gates / Done workflow. Docket is archived.
- Cursor built-ins (`/loop`, `/create-skill`, and similar) are not Hechent.
