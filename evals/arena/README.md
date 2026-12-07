# arena eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

Versions that each ran the shared checks, and a choice by the user that differed from what a single attempt would have produced, or that the user says was easier than specifying.

Record the cost of each use against a single build of the same brief, where known.

## Cut rule

Keep `arena` only if at least two of its first three real uses produce what is described above, each with its evidence recorded in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
