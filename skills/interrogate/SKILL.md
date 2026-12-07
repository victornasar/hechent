---
name: interrogate
description: Attack a plan or change from several independent angles at once, and keep only the findings an attacker proved by running something. Use when asked to stress-test, challenge, find blind spots in, or adversarially review a design, diff, or pull request.
disable-model-invocation: true
---

# Interrogate

Find what is wrong with a plan or change before it ships, using independent attackers whose findings count only when a run reproduces them.

## When to use

- The user asks to stress-test, challenge, tear apart, or find blind spots in a plan, diff, or pull request.

Not for:

- A routine review with a ticket and a proof: use `proof-review`.
- Choosing between designs: use `arena`.

## Inputs

- The target: a plan (document or message) or a change (branch, diff, pull request).
- The repository it applies to. For a plan with no code yet, findings may be proven against the current code the plan relies on.

## Procedure

1. **Choose the angles.** Pick three to five that fit the target, from: inputs at the edges (empty, huge, malformed, unicode, negative); state and order (repeats, interleaving, retries, partial failure); persistence and migration (old data, schema changes, saves); permissions and trust boundaries; time (time zones, clocks, long runs); integration (callers, consumers, external contracts); the user's path through the real artifact. Done when each angle names what it will attack.
2. **Launch the attackers.** Start one subagent per angle, each in its own scratch worktree, each given only the target, the repository, its angle, and this instruction: "Find ways this is wrong. A finding counts only with a reproduction: the exact command or script and its output, run against this code. Report each finding with its reproduction and the `file:line` it implicates. Do not fix anything." Done when every attacker has reported.
3. **Verify each finding yourself.** Re-run every reproduction. Keep it only if it reproduces and shows behavior the target's own goal says is wrong. Done when each finding is kept or discarded with a reason.
4. **Merge and rank.** Merge findings with the same root cause. Rank by consequence: data loss, security, money, and broken user paths first. Done when the list is deduplicated and ordered.
5. **Clean up.** Remove the scratch worktrees and any processes the attackers started. Done when none remain.

## Outputs

A report:

- **Findings:** for each, what is wrong, the reproduction (command and output), the implicated `file:line`, and its consequence.
- **Discarded:** claims that did not reproduce, one line each, so the user can see what was tried.
- **Angles covered,** and any angle the target's nature made irrelevant.

## Stop conditions

- The target cannot be built or run here: report what is missing; plan-level findings may still be reproduced against the existing code.

## Failure handling

- An attacker returns findings without reproductions: discard them; do not try to reason them into findings.
- An attacker modifies the target's files: discard its findings and report the violation.

## Must not

- Fix any finding. Fixing is a separate change the user starts.
- Report a finding that did not reproduce in step 3.
- Let attackers share a worktree or see each other's findings.
