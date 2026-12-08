# reflect eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

At least one new check that fails on the recreated mistake, with no paragraph of advice added in its place.

Record mistakes found, encoded, and marked one-off per use.

## Cut rule

Keep `reflect` only if at least two of its first three real uses produce what is described above, each with its evidence recorded in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

**2026-12-06, the session that built the factory skills (Hechent and somali-civ).** Mistakes found: 6. Encoded: (1) the verifier commit message leaked the experiment to race agents → `leaked_commits` check in `evals/race/race.py prepare`; proven on a clone: clean histories `[]`, recreated message flagged; (2) baseline taken with the quick test subset only → `run-ticket` step 3 tightened (observed failure recorded in its use log); (3) a verifier check imported its expected values from the code under test → already encoded in `make-verifier` step 4 and `maintain-verifier` step 5. One-off, not encoded: a stray `/tmp` write, junk code caught on rereading, one wrong expectation in a verifier check fixed before commit. No advice paragraph added. Meets the cut rule's requirement for a use.
