# statechart eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

Mermaid chart(s) and a short report from a real formal run (pass or fail), with operator-facing labels. On a failing model check, at least one shortest bug path in plain words. Record the formal command, exit code, and output directory.

## Cut rule

Keep `statechart` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
