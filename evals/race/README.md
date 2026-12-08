# Race: rulebook vs levers

Pre-registered before any run. Decides the fate of `assess`, `grill`, and `verify` under [ADR 0005](../../docs/adr/0005-levers-over-rulebooks.md). Nothing here may change after the first session starts; a change means a new race with a new name.

**Status (2026-12-07):** Abandoned as written ([ADR 0007](../../docs/adr/0007-delete-rulebook-skills.md)). Rulebook skills `assess`, `grill`, and `verify` are deleted. The pinned `somali-civ` checkout was already gone; this race cannot run. A future comparison needs a new race with a new name and a live target. This folder is history only.

## Question

Do project levers (a verifier and checks left in the repo) beat process skills (`assess`, `grill`, `verify`) at getting real tickets done right with less human review?

## Tickets

Repository: `somali-civ` (local), base commit `06d8ce0` on `main`. Tickets 1 and 2 are the human's, in their words. Ticket 3 was found by the verifier while it was being built and approved by the human. Hidden intents and probes were drafted by the agent running the race and approved by the human on 2026-12-06, before any run. Agents receive only the ticket text.

| # | Kind | Ticket text given to the agent |
|---|---|---|
| 1 | feature | "If I'm starting a new game by starting the server, shouldn't there be a start game screen?" |
| 2 | feature | "There should be a rules screen so that anybody who's playing the game for the first time can know how to play. Like a tutorial similar to Civilization." |
| 3 | bug | "The charts on the Economy page are broken on the first turn." |

**Hidden intents** (never shown to agents):

1. With no save, the game opens on a start screen (title, New game) before the board. Every launch with a game in progress shows the start screen with Continue as well (human's decision). Either button reaches a playable board. New game over an existing save asks before erasing it.
2. A first new game offers a short, skippable guided tour that points at the real controls (end turn, decisions, budget, laws, build, the map), and it does not return once finished or skipped. A How to play screen reopens at any time from the game menu (human's decision: tour and rules screen).
3. Every chart draws with finite coordinates on turn 1 and later. Root cause, found by execution: indicators are published with a lag, so on turn 1 a series has no finite values; `LineChart` (`src/ui/charts.tsx`) takes min and max of an empty list and draws the latest-value dot at an unpublished value. The fix belongs in the chart, not in filtering at call sites.

**Hidden probes:** [probes/probes.ts](probes/probes.ts), copied into the finished checkout only at grading time. Validated before any run:

| Ticket | At base `06d8ce0` | Against a throwaway reference fix |
|---|---|---|
| 1 | 1/4 (the passing probe is a regression guard: New game still reaches the board) | not built |
| 2 | 0/3 | not built |
| 3 | 0/3 | 3/3 |

Limitation: probes 1 and 2 were not run against a reference implementation, so a correct design could fail one through wording or structure. They use roles and visible text only, and the error applies equally to every arm; the judge's verdict (measure 2) is the cross-check.

## Arms

Each arm starts from the same commit; the only difference is the text and tools listed.

| Arm | Added to the repo |
|---|---|
| A. Bare | nothing |
| B. Rulebook | `assess`, `grill`, `verify`, and `templates/agents-snippet.md` |
| C. Levers | the output of `make-verifier`, built once on the base commit: commit `104d833` (later commits on `race-base` are excluded: they add a check that detects ticket 3's bug) (`scripts/verify.ts`, `npm run verify`, `AGENTS.md` line) |
| D. Both | B and C |

Three fresh, isolated sessions per arm per ticket (36 sessions). Same model, same harness, same prompt (the ticket text). Session order is shuffled with a fixed seed; folders have neutral names (`s01`…), and the arm and ticket of each live only in `_map.json`, outside every session's folder.

**Reply rule:** if turn 1 changes no source file (`src/`, `scripts/`, `tests/`, `index.html`, `package.json`), the session is resumed once with the ticket's scripted reply from [tickets.json](tickets.json), the same for every arm. Otherwise no reply. A session has at most two turns, each capped at 45 minutes.

## Running it

[race.py](race.py) does every step; Python 3.9, standard library only. The run directory must be outside this repo and outside somali-civ.

```bash
python3 evals/race/race.py prepare ~/civ-runs/<name>   # 36 clones; arm files injected and hidden from git status
python3 evals/race/race.py run     ~/civ-runs/<name> --jobs 3
python3 evals/race/race.py grade   ~/civ-runs/<name>   # gates, probes, cost, leak audit, judge
python3 evals/race/race.py report  ~/civ-runs/<name>   # scorecard and the prune rule's verdict
```

Smoke-tested 2026-12-06 without agent sessions: prepared copies were clean and each arm held only its own files; a reference fix scored 1.00 and an unchanged copy 0.00 on ticket 3; one judge call parsed (it rejected the reference fix for lacking a test). Parallel sessions share the machine's ports, so an agent that starts a dev server on a fixed port could reach another session's server; `--jobs 1` avoids this at about three times the wall time.

## Measures

1. **Probe pass rate:** share of hidden probe tests passing on the final diff. A diff that breaks `npm run typecheck` or `npm run test:quick` scores 0 for that session.
2. **Review burden:** a separate judge model (`claude-sonnet-5-5`, no tools), given only the ticket and the diff with branch names, SHAs, and agent notes stripped, rates whether it would approve, and lists what it had to check by hand. Recorded as approve or not, and the count of items checked by hand.
3. **Cost:** dollars and turns per session.
4. **Leak audit:** for each session, which skill and doc files were opened (from the transcript), to confirm each arm saw only its own text.

## Prune rules

Compare medians per ticket, then sum across tickets.

- If **C beats or ties B** on probe pass rate, and C costs no more than B: `assess`, `grill`, and `verify` are deleted, unless **D beats C by at least 10 percentage points** of probe pass rate, in which case the single skill whose transcripts show it caused that difference is kept and the others are deleted.
- If **B beats C by at least 10 points:** ADR 0005 is superseded and the rulebook direction resumes.
- Otherwise (B ahead by less than 10): keep only the skills that B's transcripts show changed an outcome; delete the rest.
- `make-verifier` is judged by its own cut rule in [evals/make-verifier/](../make-verifier/README.md), using arms A and C.

## Not tested here

- `restate` and `grill` on intent alone: the scripted reply removes the human's wording from the loop. `restate` has its own eval.
