# maintain-formal-verifier eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

A formal check re-run against current code after relevant commits, with each failure labelled **drift** (model/harness/property wrong) or **bug** (code violates the property), and either a fixed check that passes mutation-proof again or an open bug report with a counterexample. Evidence: commands and outputs.

## Cut rule

Keep `maintain-formal-verifier` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
