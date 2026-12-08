---
name: show-work
description: "Keep a reviewable decision trail for long or unattended work: one row per material decision with why, evidence pointer, and result. Use when the user asks to show your work, log decisions, or leave an audit trail for a multi-phase run they will review later."
disable-model-invocation: true
---

# Show work

Leave a trail a human can audit after stepping away. One row per material decision or checkpoint. Evidence is a pointer, not a paragraph. This is not a gate, Ticket, or Done state.

## When to use

- The user asks to show your work, keep a decision log, or leave an audit trail for a long / unattended / multi-phase run.
- A run will span many steps and they will review after the fact.
- `unattended-run` is active (it drives this skill for the trail).

Not for:

- Routine short tickets with a normal PR: use the PR and proof commands; skip the log.
- Catching up on this chat's waiting calls: use `catch-up`.
- Catching up on branches and PRs: use `recall`.
- Approval gates or Done ceremony: refuse; Hechent does not ship those.

## Inputs

- The work already underway or about to start.
- Optional path for the log. Default: `.hechent/decision-log.tsv` in the target repo (create `.hechent/` if needed). If the repo already has a log path in `AGENTS.md`, use that.

## Procedure

1. **Open or create the log.** Header row, tab-separated: `ts`, `phase`, `decision`, `why`, `evidence`, `result`. If the file exists, read the last rows. If another run may have written since, append a `start` row naming this run and the prior `ts` range you did not write. Done when the file exists with a header.
2. **Log material rows only.** Append a row when you: choose a fork; finish a verifiable unit; pivot or revert; hit a blocker; fix a gate. Skip trivial steps. Cells are single-line; strip tabs and newlines. Columns:
   - **ts:** ISO-8601.
   - **phase:** workstream name.
   - **decision:** what was chosen or done, plain words.
   - **why:** reason in plain words.
   - **evidence:** commit SHA, PR number, `file:line`, artifact path, or command whose output is saved — never a paragraph.
   - **result:** short outcome (`tests green`, `reverted`, `open`, `INCONCLUSIVE`, …).
   Done when each material checkpoint in this run has a row.
3. **Keep evidence real.** Prefer commands and paths a reviewer can open. If evidence is missing, result is `INCONCLUSIVE` and why says what was not checked. Done when no row claims success without a pointer.
4. **Index for the human.** At the end of the turn (or when asked), list open rows (`result` is `open` or `INCONCLUSIVE`) and the log path. Done when they know where to read and what is still unresolved.
5. **Do not gate.** Never block merge or further work on the log existing. Commit the log only if the user asks.

## Outputs

- The log file at the chosen path.
- The open-row index from step 4.

## Stop conditions

- User only wanted a one-shot explanation of past work with no ongoing run: write a short read-only summary from git/PR evidence instead, do not create a log, and stop.
- Repo forbids the default path: ask once for an allowed path.

## Failure handling

- Cannot write the file: print the rows that would have been appended and stop.
- Evidence pointer broken: fix the pointer or mark `INCONCLUSIVE`; do not leave a fake path.

## Must not

- Turn the log into an approval gate or Done checklist.
- Log every tool call or pad with narrative cells.
- Claim a green result without a checkable pointer.
- Commit unless asked.
