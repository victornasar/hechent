# make-idempotent eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

One state-changing operation that converges under a second run (or crash mid-way then retry), with a test or check that fails if a second run corrupts state or doubles an effect. Evidence: the failing broken version and the passing clean double-run.

## Cut rule

Keep `make-idempotent` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
