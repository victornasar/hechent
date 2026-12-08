# hechent-help eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

A short answer that names the right Hechent skill or setup step for the question, with one source file cited (skill path or public URL), and that does not start product work. When the user asked which skill to pick, the named skill matches [map.md](../../skills/hechent-help/map.md). Record the question, the skill or step recommended, and the link given.

## Cut rule

Keep `hechent-help` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

None yet.
