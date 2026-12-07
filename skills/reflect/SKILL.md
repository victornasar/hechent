---
name: reflect
description: Go back over a finished session or task, find where the agent went wrong or the user had to correct it, and turn each recurring or costly mistake into a check, test, or verifier case that would have caught it, adding prose only when nothing executable can. Use when the user says reflect, asks what went wrong, or asks to learn from a session.
disable-model-invocation: true
---

# Reflect

Change the repository so the mistakes of the last session cannot happen silently again, by encoding each one as a check rather than as advice.

## When to use

- The user says reflect, asks for a retrospective, or asks to learn from a session, ticket, or incident.

Not for:

- Fixing the product bug a mistake caused: use `run-ticket`.
- Changing a Hechent skill itself: that needs an observed failure recorded in Hechent's own evals.

## Inputs

- The session to review: the current conversation, or a transcript path, or a branch and its history.
- The repository the session worked on.

## Procedure

1. **List the mistakes.** Go through the session for: corrections from the user, reverted or rewritten work, checks that failed after a claim of success, retries of the same failing approach, facts the agent asked for that the repo answered, and decisions the agent made that were the user's. Done when each mistake is one sentence with where it happened.
2. **Find the cause of each.** Name what was missing that let it happen: a check that did not exist, a check that existed but was not run, a check that ran but could not fail, a convention nowhere written, or missing information. Done when each mistake has one cause.
3. **Choose the lever.** In order of preference: a type constraint; a lint rule; a test; a verifier check; a step wired into an existing command; and only if none can catch it, one line in `AGENTS.md`. Done when each mistake has a lever, or is marked one-off (not worth encoding) with the reason.
4. **Build each lever.** Implement it in the repo's existing tooling. Done when it runs in the normal command.
5. **Prove each lever.** Recreate the mistake in a scratch copy (the bad edit, the missing call, the wrong value) and run the lever. Done when it fails on the mistake and passes on the clean tree.
6. **Run the gates.** Done when the repo's typecheck, lint, test, and verify commands pass, or fail only as they did before.

## Outputs

- The new checks, and any `AGENTS.md` lines (one line each).
- A table: mistake, cause, lever, how the lever was proven.
- One-off mistakes with the reason they were not encoded.

## Stop conditions

- The session shows no mistakes: say so and stop; do not invent lessons.

## Failure handling

- A lever cannot be made to fail on the recreated mistake: it does not catch it. Fix or drop it.
- The cause is in the harness or a tool outside the repo: report it; do not work around it in the repo.

## Must not

- Write a paragraph of advice where a check could stand.
- Add an `AGENTS.md` line for a mistake an existing check already catches.
- Commit.
