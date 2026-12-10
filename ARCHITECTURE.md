# Architecture

How Hechent is structured. The why behind each choice lives in [PHILOSOPHY.md](PHILOSOPHY.md) (principles) and [docs/adr/](docs/adr/) (hard-to-reverse decisions). The current direction is [ADR 0005](docs/adr/0005-levers-over-rulebooks.md): build levers, not rulebooks.

Status: Stage 3. Thirty-one user-invoked tools are written. Each is judged in the field by its use log and cut rule ([skill authoring](docs/skill-authoring.md#eval-and-cut-rule)). Seven have real uses on one target repo; the rest have none yet. The old rulebook skills (`assess`, `grill`, `verify`) are deleted ([ADR 0007](docs/adr/0007-delete-rulebook-skills.md)); their evals and the abandoned race stay as history.

## Layers

| Layer | What it is | Lives in |
|---|---|---|
| Principles | What good engineering means here | `PHILOSOPHY.md` |
| Skills | Procedures an agent runs, one job each, mostly user-invoked | `skills/<name>/SKILL.md` |
| Levers | Code the skills leave in the *target* repo: verifiers, checks, tests | the target repo, where it keeps scripts and tests |
| Evals | One per live skill, with a pre-registered cut rule; plus historical race/rulebook evals | `evals/<name>/`, `evals/race/` |
| Checks | Deterministic checks on Hechent itself | `scripts/` |
| Adapters | Per-harness packaging, only where harnesses differ | `adapters/<harness>/` (when needed) |

## The loop

A ticket goes in; a branch plus a re-runnable proof comes out. The human is involved at only the two points they alone can cover: saying what they want, and accepting the result.

```
intent:  restate                 →  goal grounded in the code, ready prompt
loop:    run-ticket              →  branch + proof, in its own worktree
           proof first, seen failing; root-cause fix; all gates
           proof-review in a fresh context, fix, repeat (≤ 3 rounds)
           out-of-scope findings → follow-up tickets
levers:  make-verifier, maintain-verifier, bugs-to-tests, …
                                 →  the checks run-ticket and proof-review rely on
human:   accept on the proof     →  inspect verification artifacts, not every line
```

**Tools, not shepherding.** Each skill is invoked by name and runs to its end without a human steering it round by round. `run-ticket` closes its own review loop: it starts `proof-review` as a fresh-context subagent, fixes in-scope findings, and repeats until the review approves or three rounds pass. A skill that needs a human to carry it between steps has failed, and its use log records that.

**Proof is mutation-tested.** A check counts only once it has been seen failing. Lever skills break the effect (the state change) rather than the trigger (the button or toast). They write expected values out instead of importing them from the code under test. Both rules came from observed failures in the use logs.

**Choices by example.** Reversible decisions that are the human's are settled by example where possible: `prototype` sketches throwaway variants for a design question, `arena` builds working alternatives, and the human picks. Only irreversible or outward-facing actions block (see [Human attention is expensive](PHILOSOPHY.md#human-attention-is-expensive)).

## Skill inventory

Each row stays only while its eval's cut rule holds.

**Group** is when you invoke (Intent / Levers / Loop). **Tier** is where the lasting control sits, refining [Where facts come from](PHILOSOPHY.md#where-facts-come-from) (PHILOSOPHY merges 1–2 into one base layer):

| Tier | Meaning |
|---|---|
| 1 | Codebase shape — delete, shrink, ownership, migrate callers |
| 2 | Static constraints — types, lints, import bans |
| 3 | Runtime / formal verification — tests, verifiers, proven runs |
| 4 | Prose / judgment — intent, orientation, residual procedure |
| 5 | Human review — sample waits and verification artifacts |

Primary tier only in the table. Common straddles: `single-path` and `make-idempotent` land checks in 2–3; `prose-to-checks` / `correct` / `reflect` start from judgment and leave structure in 1–3; `arena` / `interrogate` / `blast-radius` / `proof-review` / `show-work` feed tier 5.

| Group | Skill | Tier | Invocation | Status | Job |
|---|---|---|---|---|---|
| Intent | `restate` | 4 | user | Written; no use yet | Say back the user's goal grounded in the repo, with expert terms, bar/raw-start/proof, and unconsidered points; produce a ready prompt |
| Intent | `interrogate` | 4 | user | Written; no use yet | Attack a plan or change from independent angles; keep only findings proven by a run |
| Intent | `arena` | 4 | user | Written; no use yet | Build two to four versions in separate worktrees; the user picks by example |
| Intent | `prototype` | 4 | user | Written; no use yet | Throwaway UI variants from real content behind one switcher; one sheet of screenshots with a recommendation |
| Intent | `catch-up` | 5 | user | Written; no use yet | Catch the user up on this chat since their last message; list waits with recommended picks |
| Intent | `hechent-help` | 4 | user | Written; no use yet | Answer questions about Hechent and route to the skill or setup step that owns the answer |
| Levers | `harden-boundaries` | 2 | user | Written; no use yet | Encode layer/folder import direction as a check that fails on illegal cross-wiring |
| Levers | `ban-patterns` | 2 | user | Written; no use yet | Ban escape-hatch APIs/workarounds as checks; delete justifying comments |
| Levers | `shape-types` | 2 | user | Written; no use yet | At a domain boundary, make illegal states unrepresentable; prove a bad value fails |
| Levers | `single-path` | 1 | user | Written; no use yet | Migrate callers to one API, delete the legacy path, check fails if it returns |
| Levers | `make-idempotent` | 1 | user | Written; no use yet | Make a state-changing op safe under retry; prove double-run |
| Levers | `delete-dead` | 1 | user | Written; no use yet | Remove or quarantine dead surfaces agents copy; stay-dead check when useful |
| Levers | `isolate-state` | 1 | user | Written; no use yet | Split shared mutable surfaces so concurrent writers do not clobber; ban check |
| Levers | `shrink-surface` | 1 | user | Written; no use yet | Collapse live one-caller wrappers and over-wide exports; stay-shrunk check |
| Levers | `one-owner` | 1 | user | Written; no use yet | Single write owner for a state concept; fail if writes scatter |
| Levers | `make-verifier` | 3 | user | 1 use (somali-civ) | Feature map + one command that drives the real app per feature, each check seen failing once |
| Levers | `maintain-verifier` | 3 | user | 1 use (somali-civ) | Re-check verifier and feature map against current code: cover, prune, repair hollow checks |
| Levers | `make-visual-baseline` | 3 | user | Written; no use yet | Screenshot key views at fixed widths and states, diff against accepted baselines, review sheet; each check seen failing |
| Levers | `make-formal-verifier` | 3 | user | Written; no use yet | One-command formal check (model/proof/SMT) for a high-cost property tests miss |
| Levers | `maintain-formal-verifier` | 3 | user | Written; no use yet | Re-sync formal check with code after merges; label drift vs bug; mutation-prove updates |
| Levers | `statechart` | 5 | user | Written; no use yet | Draw formal results as operator-facing Mermaid + plain bug paths for review |
| Levers | `bugs-to-tests` | 3 | user | 1 use (somali-civ) | Turn fixed bugs from history into tests proven to fail with the fix reverted |
| Levers | `prose-to-checks` | 2 | user | Written; no use yet | Turn enforceable written rules into checks proven on a violation; propose cutting the prose |
| Loop | `run-ticket` | 3 | user | 2 uses (somali-civ); the second unassisted, approved by its own review loop | Take a ticket to a branch plus re-runnable proof: checks first, root-cause fix, all gates, its own proof-review loop |
| Loop | `proof-review` | 3 | user | 4 uses (somali-civ) | Fresh context: re-run the proof, confirm checks fail at base, break the change, then read the diff |
| Loop | `blast-radius` | 3 | user | Written; no use yet | Name the one safety fact for a change and prove it by running code; report uncleared risks |
| Loop | `reflect` | 3 | user | 1 use (this repo) | Turn this session's mistakes into checks; hand recurring ones to `correct` |
| Loop | `correct` | 2 | user | Written; no use yet | Make recurring agent mistakes impossible via tier-1 levers / types / lint / test |
| Loop | `show-work` | 4 | user | Written; no use yet | Decision trail (one row per material choice with evidence pointers) for long/unattended runs; not a gate |
| Loop | `unattended-run` | 4 | user | Written; no use yet | Drain an approved ticket queue while away: each unit via `run-ticket`, trail via `show-work`, hard stops; no irreversible defaults |
| Loop | `recall` | 4 | user | 1 use, awaiting the user's confirmation | Rebuild where the user left off from git, worktrees, pull requests, and session history |

A skill is written only with its eval and cut rule. Uses are logged in `evals/<name>/README.md`.

Dropped under ADR 0005: `wayfinder`, `to-tickets`, `implement`, `ship`, `diagnose`, `review`. Deleted under [ADR 0007](docs/adr/0007-delete-rulebook-skills.md): `assess`, `grill`, `verify`. Deleted unused: `find-invariants` (property-test job folded into `bugs-to-tests` / `make-formal-verifier`). No eval showed the model needs help coding; the measured gaps were decisions and proof.

## Docket (archived)

[Docket](https://github.com/victornasar/docket) is archived ([ADR 0006](docs/adr/0006-docket-dissolves-on-redundancy.md)). Hechent has no Ticket / gates / Done handoff. Do not reintroduce one.

## Artifact model

| Artifact | Location in target repo | Written by |
|---|---|---|
| Boundary check | repo lint/CI or a small script; layer map beside it | `harden-boundaries` |
| Pattern ban | lint rule or check; failure text names the allowed path | `ban-patterns` |
| Domain types | types/parsers at the boundary in source | `shape-types` |
| Single-path ban | lint/test forbidding the deleted legacy API | `single-path` |
| Idempotent proof | test that double-runs the operation | `make-idempotent` |
| Stay-dead check | lint/test if a removed surface returns | `delete-dead` |
| Isolated write layout | per-actor paths/keys plus ban on shared writers | `isolate-state` |
| Stay-shrunk check | lint/test if deleted wrapper or banned barrel returns | `shrink-surface` |
| Write-owner ban | lint/visibility so only the owner mutates a concept | `one-owner` |
| Verifier | where the repo keeps scripts or tests, behind one entry command | `make-verifier` |
| Feature map | data next to the verifier (ids, navigation, success criteria) | `make-verifier`, `maintain-verifier` |
| Visual baseline | view list (data), baselines, check + scoped update command, review sheet in a named evidence dir | `make-visual-baseline` |
| Formal check | model/proof/SMT assets + one entry command | `make-formal-verifier`, `maintain-formal-verifier` |
| Formal chart | Mermaid + report under `.hechent/work/` or a scratch out dir | `statechart` |
| Prototype sheet | throwaway; `.hechent/work/prototype-<slug>/` when ignored, else outside the repo; never merged | `prototype` |
| Agent pointer | one line per lever in `AGENTS.md` | lever skills |
| Checks and tests | the repo's existing lint, type, and test locations | lever skills |
| Ready prompt | shown to the user; not written to disk | `restate` |
| Decision log | `.hechent/decision-log.tsv` (or path in `AGENTS.md`); TSV rows, not a gate | `show-work` |

Artifacts are code, a single pointer line, or the optional decision log. Hechent writes no Ticket / gates / Done prose into target repos ([ADR 0006](docs/adr/0006-docket-dissolves-on-redundancy.md)). [ADR 0003](docs/adr/0003-local-markdown-artifacts.md) still governs local work-file format. Where a repo has a convention, Hechent uses it.

## Orchestration

One agent by default. A subagent is used only for one of the reasons in [Minimal orchestration](PHILOSOPHY.md#minimal-orchestration): a fresh context (`proof-review`), protection of the main context from bulk reading, or independent work (parallel tickets, `arena` variants), each in its own worktree.

## Portability

The portable unit is a folder following the open Agent Skills format: `skills/<name>/SKILL.md` with `name` and `description` frontmatter ([ADR 0001](docs/adr/0001-agent-skills-as-portable-unit.md)). Repository-level instructions use `AGENTS.md`.

| Harness | Skills | Repo instructions | Source |
|---|---|---|---|
| Claude Code | `~/.claude/skills`, `.claude/skills`, plugins | `CLAUDE.md`; also loads `AGENTS.md` directly (observed in 2.1.332) | Observed on this machine |
| Codex | `~/.agents/skills`; honors `agents/openai.yaml` for invocation policy | `AGENTS.md` | Matt Pocock's link script and pstack's mirror notes |
| Grok Build | Repo-root `.cursor-plugin/plugin.json` + `plugin.json`; install via `adapters/grok-build/install.sh` into `~/.cursor/plugins/local/hechent`, `~/.grok/plugins/hechent`, project `.cursor/skills/`, and `[plugins].enabled`. Paths still use the `.cursor` prefix in the Agents Window | `AGENTS.md`, `.cursor/rules/` | Observed: personal skill links alone are not enough; plugin install + enable + restart required |
| Others | `npx skills add` (skills.sh) installs into many agents | `AGENTS.md` | pstack and Matt's install docs |

Rows sourced from other projects are unverified until Hechent is installed into each harness and the skill is observed loading. Harness-specific behavior in a skill is written as a capability ("run the tests", "ask the user").

## Repository layout

```
PHILOSOPHY.md         principles (single source)
ARCHITECTURE.md       this file
AGENTS.md             instructions for agents changing Hechent
README.md             human entry point
LICENSE               MIT
plugin.json           Agent Plugins manifest (Grok Build)
.cursor-plugin/       Grok Build plugin manifest
.cursor/skills/       project skill links for Grok Build (from install.sh)
docs/
  guide.md            walkthrough of the older rulebook skills
  skill-authoring.md  the convention every skill follows
  adr/                decisions about Hechent itself
  research/           what was learned from reference projects
scripts/
  check.py            skill convention, eval-with-cut-rule, and relative links
  tests/              tests for the checks
skills/               one folder per skill
templates/            text Hechent installs into target repos (`agents-snippet.md`)
evals/                one folder per skill, plus race/
adapters/
  grok-build/         Grok Build plugin manifest + install.sh
```

## Influences

Hechent takes ideas, not text, from pstack, Matt Pocock's skills, and rstack. What was kept and rejected is in [docs/research/references.md](docs/research/references.md).

## Non-goals

- A daemon, service, or orchestration engine. `run-ticket` runs inside the harness.
- A skill without an eval and cut rule.
- Prose documents written into target repos where a check could stand in.
- Trust gates: approval, evidence enforcement, scope enforcement, completion states. Docket is archived; do not rebuild them here ([ADR 0006](docs/adr/0006-docket-dissolves-on-redundancy.md)).
