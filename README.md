# Hechent

Ship extremely fast at high quality: leave levers in your repo so agents do the right thing by default, then take a ticket to a branch with a proof anyone can re-run. Verification is the main spend — an agent saying it works is not evidence. You say what you want; you accept the result by inspecting the proof, not every line.

## How it works

**Build levers, not rulebooks** ([ADR 0005](docs/adr/0005-levers-over-rulebooks.md)). A rulebook is prose the agent rereads on every task, and it gets less useful as models get smarter. A lever is code the agent leaves in your repo: a verifier that drives your real app, a lint, a regression test. It gets more useful as models get smarter, and anyone can re-run it.

Ideas that follow:

- **Skills are tools, not guidance.** You invoke one by name and it runs to the end on its own, like a command. It costs nothing until you call it. Nobody walks it through a ticket step by step.
- **Skills beat chat memory; levers beat skills.** Long chats and summaries drift. A skill in git (this repo, GitHub, Origin) is the same procedure every time, outside the context window — that is how routines stay consistent. A lever goes further: the constraint lives in *your* repo as a check or type, so the next agent does not need the skill reread to stay honest. Put process in versioned skills; put lasting “don’t forget X” into checks (`prose-to-checks`, verifiers, tier-1 levers).
- **Every check is seen failing.** A check that cannot fail proves nothing. Each one is proven by breaking the behavior it covers, breaking the effect (the state change) rather than the trigger (the button or toast). Expected values are written out, never imported from the code under test.
- **Verification first.** Most agent tokens on runtime work go to running the real app, fixing what fails, and leaving reusable proof — not to more code or more prose.
- **Every skill expires.** Each ships with a cut rule written before its first use. If it misses the rule, it is deleted. Models improve, and a skill that once helped can become noise.

## The loop

```
restate        your words → a goal grounded in the code, ready to hand off
run-ticket     ticket → branch + re-runnable proof
                 proof first, seen failing → root-cause fix → all gates
                 → fresh-context proof-review, fix, repeat (up to 3 rounds)
                 → anything out of scope becomes a follow-up ticket
you            accept or reject the result
```

The checks `run-ticket` relies on come from the lever tools: `make-verifier` builds them once, `maintain-verifier` keeps them honest, and `bugs-to-tests` turns past fixes into guards. You step in at two points only: saying what you want and accepting the result. When a reversible choice is yours, `arena` builds the options and you pick by looking.

## The tools

| Group | Skill | What it does |
|---|---|---|
| Say what you want | [`restate`](skills/restate/SKILL.md) | Says your goal back, grounded in your code, with the expert terms and what you haven't considered, and writes a prompt ready to hand off |
| | [`interrogate`](skills/interrogate/SKILL.md) | Independent attackers try to break a plan or change. Only findings they prove by running something count |
| | [`arena`](skills/arena/SKILL.md) | Builds two to four working versions so you choose by looking instead of specifying |
| | [`prototype`](skills/prototype/SKILL.md) | Sketches throwaway UI variants from your real content and puts their screenshots on one sheet with a recommendation |
| | [`catch-up`](skills/catch-up/SKILL.md) | Catches you up on this chat since your last message; lists waits with a recommended pick |
| | [`hechent-help`](skills/hechent-help/SKILL.md) | Answers questions about Hechent and points at the skill or setup step that owns the answer |
| Leave checks behind | [`harden-boundaries`](skills/harden-boundaries/SKILL.md) | Locks layer/folder boundaries so illegal imports fail in CI |
| | [`ban-patterns`](skills/ban-patterns/SKILL.md) | Bans escape-hatch APIs and workarounds as checks; deletes justifying comments |
| | [`shape-types`](skills/shape-types/SKILL.md) | Makes illegal domain states unrepresentable at a boundary, with a proven failure |
| | [`single-path`](skills/single-path/SKILL.md) | Migrates to one API, deletes the legacy path, fails if it returns |
| | [`make-idempotent`](skills/make-idempotent/SKILL.md) | Makes a command safe under retry; proves double-run |
| | [`delete-dead`](skills/delete-dead/SKILL.md) | Removes dead surfaces agents copy; optional stay-dead check |
| | [`isolate-state`](skills/isolate-state/SKILL.md) | Splits shared mutable state so concurrent writers stop clobbering |
| | [`shrink-surface`](skills/shrink-surface/SKILL.md) | Collapses live wrappers and over-wide exports |
| | [`one-owner`](skills/one-owner/SKILL.md) | One write owner per state concept; fails if writes scatter |
| | [`make-verifier`](skills/make-verifier/SKILL.md) | Feature map + one command that runs your real app and checks every feature, each check seen failing once |
| | [`maintain-verifier`](skills/maintain-verifier/SKILL.md) | Keeps that verifier and map honest as the code changes |
| | [`make-visual-baseline`](skills/make-visual-baseline/SKILL.md) | Screenshots your key views and fails on any unexplained pixel change, so you stop re-checking unchanged screens |
| | [`make-formal-verifier`](skills/make-formal-verifier/SKILL.md) | One-command formal check (model/proof/SMT) where tests do not reach |
| | [`maintain-formal-verifier`](skills/maintain-formal-verifier/SKILL.md) | Re-syncs that formal check after merges; labels drift vs bug |
| | [`statechart`](skills/statechart/SKILL.md) | Draws formal results as Mermaid and plain-English bug paths for human review |
| | [`bugs-to-tests`](skills/bugs-to-tests/SKILL.md) | Turns bugs you've already fixed into tests that fail if the bug comes back |
| | [`prose-to-checks`](skills/prose-to-checks/SKILL.md) | Turns written rules into checks, then proposes deleting the prose |
| Get tickets done | [`run-ticket`](skills/run-ticket/SKILL.md) | Ticket in; branch plus re-runnable proof out, reviewed by its own loop |
| | [`proof-review`](skills/proof-review/SKILL.md) | Reviews by re-running the proof and breaking the change, then reads the code |
| | [`blast-radius`](skills/blast-radius/SKILL.md) | Names the one safety fact for a change and proves it by running code |
| | [`reflect`](skills/reflect/SKILL.md) | Turns this session's mistakes into checks; hands recurring ones to `correct` |
| | [`correct`](skills/correct/SKILL.md) | Stops recurring agent mistakes with structure (levers, types, lint, test) |
| | [`show-work`](skills/show-work/SKILL.md) | Decision trail for long or unattended runs (evidence pointers, not a gate) |
| | [`unattended-run`](skills/unattended-run/SKILL.md) | Drains an approved ticket queue while you're away; proof per unit; morning handoff |
| | [`recall`](skills/recall/SKILL.md) | "Where did I leave off?" from git, worktrees, and pull requests |

The old rulebook skills (`assess`, `grill`, `verify`) are deleted ([ADR 0007](docs/adr/0007-delete-rulebook-skills.md)). Their evals and the abandoned [race](evals/race/README.md) remain as history only.

## Does it work?

Each tool you invoke is judged by its first real uses, logged with evidence in `evals/<name>/README.md`. So far, on one real game repo:

- `make-verifier` left an 11-check verifier and surfaced a real chart bug while it was being built.
- `proof-review`, in a fresh session, found that two of those checks passed with their feature broken. The fix went into the skills: break the effect, not the trigger.
- `maintain-verifier` took the verifier from 11 to 26 checks; all 37 deliberate breaks were caught.
- `run-ticket` fixed the chart bug unassisted. Its own review loop approved it after two rounds, for $2.28.
- `bugs-to-tests` turned past fixes into tests proven to fail with each fix reverted.

`restate`, `interrogate`, `arena`, `prototype`, `catch-up`, `hechent-help`, `harden-boundaries`, `ban-patterns`, `shape-types`, `single-path`, `make-idempotent`, `delete-dead`, `isolate-state`, `shrink-surface`, `one-owner`, `prose-to-checks`, `make-visual-baseline`, `make-formal-verifier`, `maintain-formal-verifier`, `statechart`, `blast-radius`, `show-work`, `unattended-run`, and `correct` have no real use yet. They stay under their cut rules until they do.

## Install

Each skill is a folder with a `SKILL.md` file.

**Claude Code** — install as a plugin, then start a new session:

```bash
claude plugin marketplace add victornasar/hechent
claude plugin install hechent@hechent
```

Skills are then available as `/hechent:run-ticket`, `/hechent:restate`, and so on.

**Grok Build** — run the adapter install (Agents Window + Terminal UI). Linking into `~/.cursor/skills/` alone does not show Hechent in `/`:

```bash
./adapters/grok-build/install.sh
```

Fully quit and reopen Grok Build, then invoke `/run-ticket` in a new chat. Details: [`adapters/grok-build/`](adapters/grok-build/).

| Agent | How |
|---|---|
| Claude Code | plugin via `claude plugin install hechent@hechent` |
| Grok Build | local plugin via `adapters/grok-build/install.sh` → `~/.cursor/plugins/local/hechent` |
| Other agents that load `SKILL.md` folders | see your agent's docs |

The tools need no pointer in your project's `AGENTS.md`. Invoke them by name, for example `/restate` and then `/run-ticket` with the prompt it writes. Optional project wording: [`templates/agents-snippet.md`](templates/agents-snippet.md). Pin this repo (or a plugin install from it) so long routines and new chats load the same skills — do not paste skill text into the thread and expect it to survive.

Tested so far with Claude Code and Grok Build (plugin from `~/.cursor/plugins/local/hechent`). Field evidence lives under [`evals/`](evals/).

## Learn more

| Read | For |
|---|---|
| [PHILOSOPHY.md](PHILOSOPHY.md) | The principles, and the evidence ladder used to judge any claim |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Loop, inventory, status, and each skill's trust-pyramid tier |
| [docs/skill-authoring.md](docs/skill-authoring.md) | How a skill is written, evaluated, and cut |
| [docs/adr/](docs/adr/) | Key design decisions and why they were made |
| [evals/](evals/) | Each skill's cut rule and use log, and the race |
| [docs/guide.md](docs/guide.md) | Short walkthrough of the lever loop |

## Contributing

A change to an existing skill needs an observed failure behind it. A new skill needs an eval with a cut rule written before its first use ([docs/skill-authoring.md](docs/skill-authoring.md)). Run the checks before proposing a change:

```bash
python3 scripts/check.py                          # skill format, eval and cut rule, links
python3 -m unittest discover -s scripts/tests -q  # tests for the checker
```

## License

[MIT](LICENSE)
