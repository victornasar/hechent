# correct eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

At least one recurring agent mistake made impossible by a structural change (type, lint, test, or tier-1 lever output), proven by recreating a past instance and seeing the new check fail. Evidence: past-mistake recreation command and failing output; clean gates.

## Cut rule

Keep `correct` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
