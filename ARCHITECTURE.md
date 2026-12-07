# Architecture

How Hechent is structured. The why behind each choice lives in [PHILOSOPHY.md](PHILOSOPHY.md) (principles) and [docs/adr/](docs/adr/) (hard-to-reverse decisions). The current direction is [ADR 0005](docs/adr/0005-levers-over-rulebooks.md): build levers, not rulebooks.

Status: Stage 3. Twelve user-invoked tools are written. Each is judged in the field by its use log and cut rule ([skill authoring](docs/skill-authoring.md#eval-and-cut-rule)). Seven have real uses on one target repo, and five have none yet. `assess`, `grill`, and `verify` are frozen and starved: do not extend them; invest in levers and the loop ([ADR 0005 amendment](docs/adr/0005-levers-over-rulebooks.md#amendment-2026-12-07)). [The race](evals/race/README.md) is built, deferred, and still decides their fate if run.

## Layers

| Layer | What it is | Lives in |
|---|---|---|
| Principles | What good engineering means here | `PHILOSOPHY.md` |
| Skills | Procedures an agent runs, one job each, mostly user-invoked | `skills/<name>/SKILL.md` |
| Levers | Code the skills leave in the *target* repo: verifiers, checks, tests | the target repo, where it keeps scripts and tests |
| Evals | One per skill, with a pre-registered cut rule; plus the race | `evals/<name>/`, `evals/race/` |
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
levers:  make-verifier, maintain-levers, bugs-to-tests, …
                                 →  the checks run-ticket and proof-review rely on
trust:   Docket, when attached   →  approval, evidence gates, independent Review, Done
```

**Tools, not shepherding.** Each skill is invoked by name and runs to its end without a human steering it round by round. `run-ticket` closes its own review loop: it starts `proof-review` as a fresh-context subagent, fixes in-scope findings, and repeats until the review approves or three rounds pass. A skill that needs a human to carry it between steps has failed, and its use log records that.

**Proof is mutation-tested.** A check counts only once it has been seen failing. Lever skills break the effect (the state change) rather than the trigger (the button or toast). They write expected values out instead of importing them from the code under test. Both rules came from observed failures in the use logs.

**Choices by example.** Reversible decisions that are the human's are settled by example where possible: `arena` builds the alternatives and the human picks. Only irreversible or outward-facing actions block (see [Human attention is expensive](PHILOSOPHY.md#human-attention-is-expensive)).

## Skill inventory

Each row stays only while its eval's cut rule holds.

| Group | Skill | Invocation | Status | Job |
|---|---|---|---|---|
| Intent | `restate` | user | Written; no use yet | Say back the user's goal grounded in the repo, with expert terms and unconsidered points; produce a ready prompt |
| Intent | `interrogate` | user | Written; no use yet | Attack a plan or change from independent angles; keep only findings proven by a run |
| Intent | `arena` | user | Written; no use yet | Build two to four versions in separate worktrees; the user picks by example |
| Intent | `grill` | model | Frozen, starved; race deferred | Resolve the user's decisions with the fewest grounded questions |
| Levers | `make-verifier` | user | 1 use (somali-civ) | Leave one command that drives the real app per feature, each check seen failing once |
| Levers | `maintain-levers` | user | 1 use (somali-civ) | Re-check a verifier against current code: cover new features, drop orphans, repair hollow checks |
| Levers | `bugs-to-tests` | user | 1 use (somali-civ) | Turn fixed bugs from history into tests proven to fail with the fix reverted |
| Levers | `prose-to-checks` | user | Written; no use yet | Turn enforceable written rules into checks proven on a violation; propose cutting the prose |
| Levers | `find-invariants` | user | Written; no use yet | Find implicit invariants; prove them with property tests or produce shrunk counterexamples |
| Loop | `run-ticket` | user | 2 uses (somali-civ); the second unassisted, approved by its own review loop | Take a ticket to a branch plus re-runnable proof: checks first, root-cause fix, all gates, its own proof-review loop |
| Loop | `proof-review` | user | 4 uses (somali-civ) | Fresh context: re-run the proof, confirm checks fail at base, break the change, then read the diff |
| Loop | `reflect` | user | 1 use (this repo) | Turn a session's mistakes into checks proven on the recreated mistake |
| Loop | `recall` | user | 1 use, awaiting the user's confirmation | Rebuild where the user left off from git, worktrees, pull requests, and session history |
| Starved | `assess` | model | Frozen, starved; race deferred | Set planning path and verification level; apply authority boundaries |
| Starved | `verify` | model | Frozen, starved; race deferred | Read-only verification at a depth set by risk |

A skill is written only with its eval and cut rule. Uses are logged in `evals/<name>/README.md`.

Dropped under ADR 0005: `wayfinder`, `to-tickets`, `implement`, `ship`, `diagnose`, `review`. No eval showed the model needs help coding; the measured gaps were decisions and proof.

## Relationship to Docket

Hechent owns engineering **capability**. [Docket](https://github.com/victornasar/docket) owns engineering **trust**: whether work stayed inside an approved contract and has enough current evidence to be Done. They are separate products, each useful alone ([ADR 0004](docs/adr/0004-docket-separate-optional-trust-layer.md)). The handoff, ownership, and reporting rules are in [DOCKET-INTEGRATION.md](DOCKET-INTEGRATION.md).

- **A lever is not evidence enforcement.** Hechent builds and runs checks. Docket decides whether evidence is current and sufficient.
- **Proof review is not trust review.** Hechent's review judges the code and the proof. Docket's Review judges whether the contract and evidence justify Done.
- With Docket attached, `run-ticket` works from an approved Docket Ticket, and its proof goes into the Ticket's Evidence through Docket's own commands.

## Artifact model

| Artifact | Location in target repo | Written by |
|---|---|---|
| Verifier | where the repo keeps scripts or tests, behind one entry command | `make-verifier` |
| Agent pointer | one line per lever in `AGENTS.md` | lever skills |
| Checks and tests | the repo's existing lint, type, and test locations | lever skills |
| Ready prompt | shown to the user; not written to disk | `restate` |

Artifacts are code or a single pointer line. Hechent writes no prose documents into target repos ([ADR 0003](docs/adr/0003-local-markdown-artifacts.md) still governs the format of any local work file a planned skill needs). Where a repo has a convention, Hechent uses it.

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
DOCKET-INTEGRATION.md the optional handoff to Docket
AGENTS.md             instructions for agents changing Hechent
README.md             human entry point
LICENSE               MIT
plugin.json           Agent Plugins manifest (Grok Build)
.cursor-plugin/       Grok Build plugin manifest
.cursor/skills/       project skill links for Grok Build (from install.sh)
docs/
  guide.md            walkthrough of the older rulebook skills, standalone and with Docket
  skill-authoring.md  the convention every skill follows
  adr/                decisions about Hechent itself
  research/           what was learned from reference projects
scripts/
  check.py            skill convention, eval-with-cut-rule, and relative links
  check_docket.py     checks that Docket still has the surface Hechent depends on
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
- Trust gates: approval, evidence enforcement, scope enforcement, completion. Those are Docket's.
