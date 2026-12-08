# make-formal-verifier eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

One entry-point command that checks a stated property, proven by catching a deliberate break in the real covered code, plus an `AGENTS.md` line naming the command and property. Record tool, bounds, and whether the current code passed or failed with a counterexample in code terms.

## Cut rule

Keep `make-formal-verifier` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
