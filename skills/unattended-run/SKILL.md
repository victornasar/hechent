---
name: unattended-run
description: "Run an approved ticket queue unattended: each unit through run-ticket with proof, a show-work trail, hard stops on red gates or irreversible needs, and a morning handoff. Use when the user will step away (overnight, automation, long routine) and wants Hechent to keep shipping bounded work."
disable-model-invocation: true
---

# Unattended run

Ship a pre-approved queue while the human is away. This skill is glue: it does not invent scope, merge to default, or replace the harness clock (Automations / cron / Origin routine). Each unit is a normal `run-ticket` with a trail in `show-work`.

## When to use

- The user asks for unattended, overnight, autonomous, or “keep going while I’m away” work on a named queue or a small set of tickets.
- A harness wakes this agent on a schedule with a brief that already lists tickets or a pinned goal.

Not for:

- A fuzzy goal with no queue: stop and ask for `restate`, or refuse open-ended “improve the codebase.”
- One ticket while the user is present: use `run-ticket`.
- Contested design the human must see: leave that unit for them; do not fake `arena` picks.
- Harness setup (cron, model budgets): that lives outside Hechent.

## Inputs

- **Queue:** ordered tickets (text, issue URLs, or paths). Optional max units and wall-clock/budget hint from the user or harness.
- **Repository** with gates (typecheck / test / verifier). Prefer a repo that already has a verifier; if none, say so in the handoff and still run gates you find.
- **Authorization line** from the user: what irreversible actions, if any, are pre-allowed (default: none).

## Procedure

1. **Freeze the queue.** Write the ordered list into the run brief (and the first `show-work` rows). Reject items that are still the human’s product call with no default. Done when every unit is a one-paragraph ticket with observable done-looks-like, or is marked **skipped-needs-human**.
2. **Start the trail.** Follow `show-work`: open `.hechent/decision-log.tsv` (or the repo’s path), `start` row for this run. Done when the log path is known.
3. **Baseline once.** On the default branch (or a clean worktree from it), run the repo’s gates. Record results in the log. If the verifier or full suite is already red for reasons outside the queue, note **baseline-red** and only proceed on units that cannot make it worse, or stop if the user required green baseline. Done when baseline is recorded.
4. **Drain the queue in order.** For each unit:
   - If skipped-needs-human: log and continue.
   - Follow `run-ticket` end-to-end (proof first, review loop), giving each unit its own worktree: finished units stay in flight side by side, which is `run-ticket`'s concurrent-work condition for isolation. Keep the main context on queue state and log rows; use subagents for `proof-review` and for bulk reads as that skill already does.
   - After each unit: append `show-work` rows (branch/worktree, proof command + result, follow-ups).
   - **Stop the whole run** (do not start the next unit) if: a gate goes newly red and is not fixed inside that ticket’s three review rounds; proof is `INCONCLUSIVE`; budget/max units hit; an irreversible action is required and was not pre-authorized; the next unit depends on a human pick.
   Done when the queue is drained or a stop rule fired.
5. **Never do irreversible work.** No merge to default/main, no deploy, no production data delete, no messages to people, no force-push — unless the authorization line named that exact action. Leave PRs uncreated unless the user asked for them in the brief; prefer finished worktrees/branches.
6. **Morning handoff.** Write a short brief: units done (branch + proof command + pass/fail), units stopped (reason), units skipped-needs-human, log path, recommended next invoke (`catch-up` in this chat, or `recall` across branches). Do not mark Done as a product state. Done when the human can accept/reject from proof artifacts alone.

## Outputs

- Worktrees/branches per finished unit (and `run-ticket` reports).
- Updated `show-work` log.
- The morning handoff from step 6.

## Stop conditions

- Empty or missing queue: stop after saying what to provide.
- First unit fails review loop with in-scope defects still open: stop the run; do not “push through” later tickets on a broken base.
- Harness kills the session: leave the log consistent so a later run can `start` and resume from the first unfinished unit.

## Failure handling

- `run-ticket` blocked on a human question: mark that unit skipped-needs-human, log it, continue only if later units are independent; otherwise stop.
- No verifier and weak tests: proceed only on units with checks you write and mutation-prove inside `run-ticket`; state the thin safety net in the handoff.

## Must not

- Invent tickets or expand scope beyond the frozen queue.
- Merge, deploy, or other irreversible actions without pre-authorization.
- Skip proof or the review loop to go faster.
- Replace `run-ticket` with a custom ad-hoc implementer.
- Commit unless the user asked (per `run-ticket`).
