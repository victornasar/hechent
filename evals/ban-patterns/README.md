# ban-patterns eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

At least one banned pattern (API, workaround, or justifying-comment class) encoded as a check that fails on a deliberate violation, plus deletion of any justifying comments that only restated that ban. Evidence: failing violation run, passing clean run, and the comment diff if any.

## Cut rule

Keep `ban-patterns` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
