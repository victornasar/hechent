# interrogate eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

At least one finding that reproduced when re-run and that the user agrees is a real defect.

Record findings kept and discarded per use.

## Cut rule

Keep `interrogate` only if at least two of its first three real uses produce what is described above, each with its evidence recorded in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
