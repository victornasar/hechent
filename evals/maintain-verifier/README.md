# maintain-verifier eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use. Renamed from `maintain-levers` (same job, parallel to `make-verifier`).

## What a use must produce

At least one hollow, stale, orphaned, or missing check found and fixed, each fix proven by a mutation.

Record the verifier's check count and mutation catch rate before and after.

## Cut rule

Keep `maintain-verifier` only if at least two of its first three real uses produce what is described above, each with its evidence recorded in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

**2026-12-06, somali-civ `race-base`, unassisted** (invoked as `/maintain-levers` before the rename; verifier command and a review's findings; 56 turns plus follow-up, $3.93, about 18 minutes). Checks went from 11 to 26. It rewrote the two hollow checks (`law`, `inspector`), found three more weak spots of the same kind (expected quarters imported from the game's own `nextQuarter`; one check whose step did nothing), and added 15 checks for uncovered features. It made 37 effect-level breaks and reported all 37 caught. Its new `pages-render` check fails on a real product bug (NaN chart coordinates), left failing as the skill directs. Verified independently afterwards: `npm run verify` 25/26, with only `pages-render` failing; the review's six previously uncaught breaks (law not applied, wrong inspector panel, budget slider, institutions, foreign deals, lens toggle) each now fail at least one check. Committed on `race-base` as `2c0a866`. The race stays pinned to the earlier verifier `104d833`, because `pages-render` detects race ticket 3's bug. Meets the cut rule's requirement for a use.
