# run-ticket eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

A branch whose new checks failed at base and pass at head, with every gate passing or unchanged from base, and which the user accepts without asking for a redo of the approach.

Track the user's review effort per use: changes requested before acceptance.

## Cut rule

Keep `run-ticket` only if at least two of its first three real uses produce what is described above, each with its evidence recorded in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

**2026-12-06, somali-civ, ticket "The charts on the Economy page are broken on the first turn."** Branch `ticket/economy-chart-first-turn` (uncommitted, worktree `~/Documents/somali-civ-tickets/economy-chart-first-turn`). Root cause: `src/ui/charts.tsx` took min and max of an empty list when every value of a lagged indicator was unpublished (NaN), and drew the latest-value dot at an unpublished quarter. Proof: `npx vitest run tests/charts-visual.test.ts` 2 failed at base, 4/4 passed at head, 2 failed again with the fix reverted; `npm run typecheck` exit 0; `npm run test:quick` 129 passed at base and head. `npm test` at head failed two map tests that also fail in the same worktree without the fix (the worktree has no prebuilt `dist/`; on `main` they pass against it). Outcome against the cut rule: pending the user's acceptance.

**Change from this use:** step 3 now requires the full test command at base, run in the worktree itself. Observed failure: the baseline covered only `test:quick`, so the map-test failures surfaced after the fix and needed a second run to attribute.

**Change after the first use (2026-12-06):** two observed failures. (1) Step 5's search for the same pattern looked only at the syntax of the changed line and missed the identical bug in the forecast line, which `proof-review` found. Step 5 now searches by behavior. (2) The user had to be offered a second round by hand after the review requested changes; the user's direction is that skills run tickets without being steered. The review loop (step 8) now runs inside the skill, up to three rounds, and out-of-scope findings come back as follow-up tickets.

**2026-12-06, second use, unassisted.** Same ticket, one invocation (`/run-ticket The charts on the Economy page are broken on the first turn.`) in a fresh clone (`~/civ-runs/tool-test`) with only `run-ticket` and `proof-review` installed; nobody intervened. 34 turns, $2.28, 15 min. Branch `ticket/economy-charts-turn1` (uncommitted). It shows "No published figures yet" for empty charts, puts the dot on the latest published figure, joins the forecast line, and fixes a repeated axis label. It found that late-published indicators broke Inspector charts for 4 turns. Proof: `tests/economy-charts.test.ts` 6/6 fail at base and 6/6 pass at head, and each part of the fix undone alone fails at least one test. Re-run independently afterwards: 6 passed, `npm run typecheck` exit 0. `npm test` has the same two map-test failures at base and at head. Review loop: two fresh subagents, each given the `proof-review` path and none of the author's reasoning. Round 1 requested changes (3 checks that could pass with the fix broken, plus the forecast bug) and round 2 approved. One follow-up ticket returned: the map tests' doubled React plugin. Every finding from the first use's review was resolved without help. Meets the cut rule's requirement for a use.
