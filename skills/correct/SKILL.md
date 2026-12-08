---
name: correct
description: "Find mistakes agents keep repeating in this repo and make each one impossible: prefer architecture and types, then a lint or test whose failure names the fix. Prove each check on a real past instance. Use when the user says correct, or after the same correction appears more than once."
disable-model-invocation: true
---

# Correct

Change the repository so recurring agent mistakes cannot happen again. Prefer structural levers over prose; prove each fix against a real past instance of the mistake.

## When to use

- The user says correct, or asks to stop agents repeating the same mistakes in this repo.
- The same correction has appeared more than once (chat, PR review, or revert).

Not for:

- One session's mistakes with no proof they recur: use `reflect`.
- One open product bug: use `run-ticket`.
- Auditing AGENTS.md into checks in bulk: use `prose-to-checks`.
- Editing Hechent's own skills: needs an observed failure in Hechent's evals.

## Inputs

- A repository.
- Evidence of recurrence: user list, repeated review comments, `reflect` output, or search of PRs/issues/chat notes for the same correction.

## Procedure

1. **Collect recurring mistakes.** List each as one sentence: what the agent did wrong, how you know it happened more than once, and `file:line` or transcript evidence for at least one past instance. Drop one-offs. Done when every kept item has recurrence evidence.
2. **Pick the highest lever that fits.** For each mistake, prefer in order and **invoke the matching skill when it owns the job** instead of reinventing it:
   - Wrong layer wiring → `harden-boundaries`
   - Escape-hatch API / justifying comments → `ban-patterns`
   - Illegal value still representable → `shape-types`
   - Dual API / legacy path → `single-path`
   - Shared mutable file between writers → `isolate-state`
   - Scattered writes to one concept → `one-owner`
   - Live wrapper bloat → `shrink-surface`
   - Dead surface agents copy → `delete-dead`
   - Otherwise: type constraint, then lint, then test, then one `AGENTS.md` line only if nothing executable works.
   Done when each mistake has a chosen lever or skill.
3. **Apply.** Run the named skill to completion, or implement the type/lint/test in the repo's existing tooling. Failure messages must name the allowed fix. Done when the change is in the tree.
4. **Prove on a past instance.** In a scratch worktree, recreate one historical instance of the mistake (the bad import, call, value, or write). Run the new check. Done when it fails on that recreation and the clean tree passes gates.
5. **Search for siblings.** Grep for the same pattern elsewhere; fix or queue them. Done when in-scope hits are fixed or listed for the human.
6. **Report.** Table: mistake, recurrence evidence, lever/skill used, proof command and result, remaining hits.

## Outputs

- Structural changes and checks in the target repo.
- The report from step 6.

## Stop conditions

- No recurring mistakes: say so and stop.
- More than about five recurring classes: do the costliest three first; list the rest.

## Failure handling

- Recreating the past mistake is impossible (history rewritten): plant a minimal equivalent violation and say so.
- The only fix is a product decision: stop and ask; do not encode a guess as a lint.

## Must not

- Add AGENTS.md advice when a check can exist.
- Duplicate a tier-1 skill's procedure inline when that skill should run.
- Copy pstack `/correct` text; leave levers, not a persona.
- Commit.
