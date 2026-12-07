# proof-review eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

A verdict whose proof results were re-run in the review (commands and exit codes at head and base), and at least one of: a defect or hollow check that the author's own report missed, or an approval later confirmed by the change working in use.

A review that only restates the author's report counts as a failed use.

## Cut rule

Keep `proof-review` only if at least two of its first three real uses produce what is described above, each with its evidence recorded in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

**2026-12-06, somali-civ, review of `run-ticket`'s Economy chart fix.** Fresh `claude -p` session that had not seen the author's reasoning; 24 turns, $0.80, 196 s; left the change's files untouched (`git status` identical before and after) and removed its scratch worktrees. Proof re-run at head (4/4) and base (Economy and console tests fail, 26 NaN attributes). Four breakages: 2 caught, 2 uncaught (an off-by-one in `lastFinite`, and returning the first finite value instead of the last): the new test covers only turn 1. Findings the author's report missed: the empty-data fallback draws a misleading `$0B–$1B` axis instead of a "no figures yet" state (seen in a head screenshot); the forecast line at `charts.tsx:55` has the same unpublished-last-value bug the fix addressed for the dot; turn 2 is also all-unpublished and untested. Verdict: request changes. Meets the cut rule's requirement for a use.

This is also an observed failure of `run-ticket`: its step 5 search for other instances of the pattern looked only for `Math.min(...)`/`Math.max(...)` and missed the same last-value bug in the forecast line. Not yet acted on; the loop (`run-ticket` then `proof-review`) caught it as designed.

**2026-12-06, three branches of somali-civ, unassisted (`/proof-review` from the user's normal skill setup, one fresh session each, run in parallel; every branch's files identical before and after).**
- `ticket/economy-charts-turn1` ($0.82, 336 s): approve. 4 of 5 breaks caught; the uncaught one (the empty-chart `lo/hi` fallback) has no visible effect, reported as a nit. Found that the new test runs in `test:quick` and needs Chrome. Also compared the SVG on turn 13 at base and head to show later turns are unchanged.
- `tests/past-fixes` ($0.52, 138 s): approve. Noticed `main` already contains the fixes, so it built its own base by reverting only the two fix lines. One break not caught (rewording "attack" as "strike"), with a tighter assertion suggested. Found the Foreign page panel still says the Houthis "attack shipping" before any campaign, a question about the original fix's intent.
- `race-base` ($0.63, 352 s): request changes. Two hollow checks and four uncovered features (see the make-verifier use log). These were defects the verifier's own build-time mutation pass missed.
All three meet the cut rule's requirement for a use.
