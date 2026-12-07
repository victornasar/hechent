# bugs-to-tests eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

At least one new test per use that was seen failing with its fix reverted, and a suite that still passes.

Count fixes found, already guarded, newly guarded, and skipped.

## Cut rule

Keep `bugs-to-tests` only if at least two of its first three real uses produce what is described above, each with its evidence recorded in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

**2026-12-06, somali-civ.** History search found 2 candidates; kept 1 (`2f02b3a`, eight behavior fixes), skipped `3be8729` (typecheck cleanup, no behavior change). Reverting `2f02b3a`'s source hunks failed 5 existing tests: six of eight behaviors already guarded. Two unguarded: the Yemen line before any campaign (`houthis.ts`) and the goal gate's reason in the goal list (`Goals.tsx`). New tests on branch `tests/past-fixes` (uncommitted, worktree `~/Documents/somali-civ-tickets/past-fixes-tests`): `tests/houthis.test.ts` "describes no attacks while no campaign has started", `tests/goals.test.tsx` (2 tests). With each fix reverted alone, its test failed (1 failed each); restored, `npm run test:quick` 132 passed, typecheck exit 0. Meets the cut rule's requirement for a use.
