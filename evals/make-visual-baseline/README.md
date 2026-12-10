# make-visual-baseline eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

The skill exists so the user stops re-checking unchanged screens by eye ([pstack review](../../docs/research/references.md#third-review-2026-12-10-ui-without-the-human-as-bottleneck)). A use is judged on caught regressions and false alarms, not on screenshot count.

## What a use must produce

1. **Stable:** three consecutive runs of the check at `HEAD` with zero differing pixels, output recorded.
2. **Catches what matters:** after the skill finishes, the human writes five one-line visual regressions (spacing, colour, font, wrap, hidden element) never shown to the agent, applies them one at a time, and runs the check. At least four of five fail.
3. **Quiet when nothing changed:** over the next ten UI changes on that repo, the check fails without a real visual change (noise) at most once.

Record for each use: the view count, the run time, the planted results, and over the ten changes, how often the user opened the app to re-check a screen the sheet already covered.

## Cut rule

Keep `make-visual-baseline` only if at least two of its first three real uses meet all three points above, each with its evidence recorded in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
