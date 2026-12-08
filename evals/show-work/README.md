# show-work eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

A decision trail file (TSV or the repo's chosen format) with one row per material decision or checkpoint, each with evidence that is a pointer (commit, `file:line`, command output path, PR), not a paragraph — and a short index of open rows. Not a gate or Done state. Evidence: the file exists and at least three rows cite real pointers from the run.

## Cut rule

Keep `show-work` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
