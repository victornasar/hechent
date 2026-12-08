---
name: proof-review
description: "Review a change in a fresh context by re-running its proof first: confirm each check fails without the change and passes with it, break the change to see the proof catch it, then read the diff for root cause and spread. Use when asked to review a branch, diff, or pull request that should come with checks."
disable-model-invocation: true
---

# Proof review

Decide whether a change does what its ticket asks by executing its proof, then judge the code, so approval rests on runs, not on reading.

## When to use

- The user asks for a review of a branch, diff, or pull request, especially one produced by `run-ticket`.

Not for:

- What a change could break outside the diff when there is not yet a proof suite: use `blast-radius`.
- A change with no ticket or stated goal: ask what it is meant to do first.

## Inputs

- The ticket or stated goal.
- The change: a branch, commit range, or pull request.
- The proof commands, if the author listed them. If not, find the repo's gates (`AGENTS.md`, package manifest, `Makefile`) and treat their absence as a finding.

Run in a context that has not seen the author's reasoning. If you wrote the change, say so in the report.

## Procedure

1. **Expectations before the diff.** From the ticket alone, write the observable outcomes a correct change produces. Done when each outcome is one checkable sentence.
2. **Check out both revisions** into separate scratch worktrees: the change's head and its merge base. Done when both build or install.
3. **Re-run the proof at head.** Run every listed command and every gate. Record the exit code and the relevant output. Done when each has a recorded result.
4. **Run the new checks at base.** Copy the change's new or changed tests and checks into the base worktree and run them. Done when each has failed at base. A check that passes at base proves nothing about the change: record it as a finding.
5. **Break the change.** In the head worktree, make two or three small edits that a wrong implementation would plausibly contain (drop a branch, flip a condition, return early) and run the proof after each. Done when each edit is caught, or recorded as uncaught.
6. **Map outcomes to evidence.** For each expectation from step 1, name the check that proves it. Done when every expectation is marked proven (with the check) or unproven.
7. **Read the diff.** Look for: the fix sitting at the symptom instead of the cause (guards, catches, clamps, retries); a new pattern the next change will copy; duplicated logic; changed behavior outside the ticket. Search for other instances of the fixed bug pattern. Done when every finding cites `file:line`.
8. **Clean up.** Remove the scratch worktrees. Done when `git worktree list` no longer shows them.

## Outputs

A report:

- **Verdict:** approve, or request changes.
- **Proof results:** each command, at head and at base, with exit codes.
- **Uncaught breakages** from step 5.
- **Expectations:** proven or unproven, each with its check.
- **Findings:** each with `file:line`, what is wrong, and the evidence (a run, or the line that shows it).

Approve only when every expectation is proven and no finding is a defect.

## Stop conditions

- The change does not build or install at head: report that and stop.
- The proof cannot run here (missing secrets, hardware): report what is missing; the verdict is request changes, with "proof not reproducible" as a finding.

## Failure handling

- A gate fails at head and at base identically: note it as pre-existing, not as a finding against the change.
- The repo has no test or verify command: the verdict cannot be approve on executed evidence; say so and suggest `make-verifier`.

## Must not

- Edit the change's files or push to its branch.
- Approve on reading alone.
- Count a check as proof without having seen it fail at base.
- Claim the change is Done for the human; report the verdict and proof only.
