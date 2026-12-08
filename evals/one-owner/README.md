# one-owner eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

One state concept with a single owner module or type for writes, callers updated, and a check that fails when a second writer mutates that state outside the owner. Evidence: failing violation run and passing clean gates.

## Cut rule

Keep `one-owner` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
