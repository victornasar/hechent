# delete-dead eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

At least one dead or legacy surface removed from the agent-reachable API (export, route, script, or entry), or quarantined behind a check that fails if it is used again. Evidence: proof it had no live callers (or human-approved quarantine), clean gates, and the failing reintroduction check when applicable.

## Cut rule

Keep `delete-dead` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
