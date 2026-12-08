# shrink-surface eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

A measurable shrink of agent-facing surface (deleted one-caller wrappers, collapsed layers, or narrowed exports) with gates still green, and at least one check that fails if a removed wrapper or export pattern returns. Evidence: before/after counts, clean gates, failing reintroduction.

## Cut rule

Keep `shrink-surface` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
