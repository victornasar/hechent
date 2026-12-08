# unattended-run eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

An ordered queue of tickets (or one explicit goal split into landable units), each run through `run-ticket` (or stopped with a labelled reason), a `show-work` trail with evidence pointers per finished or stopped unit, no irreversible actions (merge to default, deploy, delete production data, outbound messages) unless the user pre-authorized that exact action in the brief, and a morning handoff the user can finish with `catch-up` / proof inspection. Evidence: worktree/branch paths, proof commands and results, log path.

## Cut rule

Keep `unattended-run` only if at least two of its first three real uses produce what is described above, each with evidence in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use, or if a use expands into open-ended “improve the codebase” without a queue. Re-run the three-use check when the model changes.

## Use log

None yet.
