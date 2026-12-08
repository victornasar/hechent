# isolate-state eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

At least one shared mutable surface (file, key, branch, or object) split so concurrent writers no longer share it, plus a check that fails if a second writer targets that shared surface again. Evidence: failing violation run and passing clean gates.

## Cut rule

Keep `isolate-state` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
