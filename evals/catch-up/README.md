# catch-up eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

A read-only brief since the user's last message in this chat: what changed in plain words (under ~100 words of narrative), every item still waiting on the user with a recommended pick and evidence the reply alone is enough to decide, and no invented action items. Evidence: the brief cites checkable state (PR link, check result, open question already asked).

## Cut rule

Keep `catch-up` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
