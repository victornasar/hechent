# blast-radius eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

One named safety fact for the change, proven by running real code (test, script, or verifier) at evidence-ladder rung 4 or 5, or explicitly marked unproven with what blocked the run. A grep-only caller list alone does not count.

## Cut rule

Keep `blast-radius` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
