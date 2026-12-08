---
name: reflect
description: "After one finished session, turn that session's mistakes into checks proven on a recreation of the mistake. Use when the user says reflect or asks to learn from this session—not for repo-wide recurring mistakes (use correct)."
disable-model-invocation: true
---

# Reflect

Encode **this session's** mistakes as checks in the target repo so the same failure cannot pass silently next time. For mistakes that already recur across sessions or PRs, stop listing them here and use `correct`.

## When to use

- The user says reflect, asks for a retrospective on **this** session, ticket, or incident transcript.

Not for:

- Recurring mistakes across many sessions or the whole repo: use `correct`.
- Fixing the product bug a mistake caused: use `run-ticket`.
- Bulk AGENTS.md → checks: use `prose-to-checks`.
- Changing a Hechent skill itself: needs an observed failure in Hechent's own evals.

## Inputs

- The session to review: the current conversation, a transcript path, or a branch and its history for this task.
- The repository the session worked on.

## Procedure

1. **List the mistakes.** From this session only: user corrections, reverted work, checks that failed after a success claim, retries of the same bad approach, facts asked that the repo answered, decisions the agent took that were the user's. Done when each is one sentence with where it happened.
2. **Split recurring vs session-local.** If the same mistake already happened before this session (user says so, or prior PRs/reflect logs show it), move it to a **hand off to `correct`** list and do not invent a one-off check here. Done when each item is session-local or handed off.
3. **Find the cause of each session-local mistake.** Missing check, check not run, check that could not fail, unwritten convention, or missing info. Done when each has one cause.
4. **Choose the lever.** Prefer: type; lint; test; verifier case; step in an existing command; else one `AGENTS.md` line. If a tier-1 skill owns the job (`ban-patterns`, `harden-boundaries`, …), invoke that skill instead of hand-rolling. Done when each has a lever or is marked one-off with reason.
5. **Build and prove.** Implement in existing tooling. Recreate the mistake in a scratch copy; the lever must fail on it and pass on the clean tree. Done when every kept lever is proven.
6. **Run the gates.** Done when typecheck, lint, test, and verify pass, or fail only as before.
7. **Hand off.** If the hand-off list is non-empty, tell the user to run `correct` (or run it if they asked to continue). Done when the list is empty or handed off clearly.

## Outputs

- New checks / skill outputs for session-local mistakes.
- Table: mistake, cause, lever, proof.
- One-offs with reasons; hand-off list for `correct`.

## Stop conditions

- No mistakes in the session: say so and stop.
- Every mistake is recurring: produce only the hand-off list and stop (or continue into `correct` if asked).

## Failure handling

- Lever cannot fail on the recreated mistake: fix or drop it.
- Cause is outside the repo (harness): report it; do not fake a repo check.

## Must not

- Write a paragraph of advice where a check could stand.
- Encode a clearly recurring cross-session mistake only in this skill—use `correct`.
- Commit.
