# find-invariants eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

At least one property kept in the suite after passing a large run, or one counterexample the user confirms is a bug.

Record invariants found, proven, broken, and rewritten per use.

## Cut rule

Keep `find-invariants` only if at least two of its first three real uses produce what is described above, each with its evidence recorded in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
