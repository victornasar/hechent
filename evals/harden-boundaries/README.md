# harden-boundaries eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

At least one layer or folder boundary encoded as a check that fails on a deliberate illegal import or dependency, and passes on the clean tree. Evidence: the failing command output and the passing clean run.

## Cut rule

Keep `harden-boundaries` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
