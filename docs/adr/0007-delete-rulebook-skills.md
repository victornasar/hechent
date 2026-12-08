# 0007: Delete the rulebook skills

**Status:** Accepted, 2026-12-07. Supersedes decision 5 and the 2026-12-07 amendment of [ADR 0005](0005-levers-over-rulebooks.md) (keep `assess` / `grill` / `verify` frozen for a deferred race). Does not reopen ADR 0005's lever direction.

## Context

`assess`, `grill`, and `verify` were frozen and starved while a rulebook-vs-levers race was meant to decide their fate. The race is deferred with no target; its pinned checkout is gone, so it cannot run as written. Leaving the skills installed kept dead inventory agents could still load, while docs told people not to use them.

Skills expire when the environment or the model absorbs the job ([PHILOSOPHY.md](../../PHILOSOPHY.md#skills-expire)). A deferred control arm that will not run is not a reason to keep process prose in the live skill set.

## Decision

1. **Delete** `skills/assess`, `skills/grill`, and `skills/verify` (and their harness links).
2. **Abandon** the deferred race in [evals/race/](../../evals/race/README.md) as written. A future comparison needs a new race with a new name and a live target.
3. **Keep** `evals/assess`, `evals/grill`, `evals/verify`, and `evals/race` as history. They are not a live contract and are not skills.
4. **Do not reintroduce** model-invoked planning/verification routing. Intent gaps use `restate`, `arena`, and `interrogate`; proof uses levers plus `run-ticket` / `proof-review`.

## Why

- Starving without deleting left the same failure mode Docket had: agents still follow dead paths.
- The race cannot produce a verdict without a new target; keeping the rulebook arm "for control" was fiction.
- Lever and loop tools are the forward product; rulebook skills were temporary patches for older model gaps.

## Consequences

- [ARCHITECTURE.md](../../ARCHITECTURE.md) inventory drops the three skills and the starved group.
- [`templates/agents-snippet.md`](../../templates/agents-snippet.md) no longer points at them.
- Historical RESULTS stay; cut rules for deleted skills do not apply to live inventory.
- ADR 0005 decisions 1–4 and 6 stand. Decision 5 is void.

## Alternatives rejected

- **Keep them frozen until a successor race runs.** Indefinite dead inventory.
- **Delete the eval folders too.** Throws away measured evidence that justified moving off the rulebook.
- **Port grill into a new user-invoked skill now.** No field failure shows the gap; `restate` and `arena` cover the intent cases that earned keep under ADR 0005.
