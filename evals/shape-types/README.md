# shape-types eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

At least one domain boundary where an illegal state that previously compiled or parsed no longer can (type, brand, or parse-at-boundary), with a check or typecheck failure proven on a scratch violation and a clean tree that still passes. Evidence: both command outputs.

## Cut rule

Keep `shape-types` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
