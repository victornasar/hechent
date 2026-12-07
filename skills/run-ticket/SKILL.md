---
name: run-ticket
description: "Take one ticket to a finished, reviewed change on its own branch without the user steering: checks written first and seen failing, a root-cause fix, every gate green, then fresh-context review rounds until approved. Use when the user hands over a ticket, issue, or bug report and asks for it to be done."
disable-model-invocation: true
---

# Run ticket

Turn one ticket into a reviewed branch whose diff does what the ticket asks, with the commands that prove it, so the user receives finished work and a proof to re-run, not a draft to steer.

## When to use

- The user gives a ticket, issue, bug report, or one-paragraph request and asks for it to be done.

Not for:

- A rough idea whose goal is unclear: ask the user to run `restate` first.
- A contested design choice the user wants to see options for: suggest `arena`.
- Several dependent tickets at once: run them one at a time, in dependency order.

## Inputs

- The ticket text, or a path or issue number to read it from.
- A repository with a default branch. If Docket is attached (a `.docket/` directory or Docket rules in `AGENTS.md`), an approved Docket Ticket for this work. Without one, stop: drafting and approval are Docket's process, not this skill's.

## Procedure

1. **Read the ticket and sort what it leaves open.** List each open point as settled by the repo (look it up), yours (reversible, a sensible default exists: choose it and record it as an assumption), or the human's (irreversible, outward-facing, or no defensible default). Done when no point is unsorted. If any point is the human's, ask those questions together, each with a recommendation, and wait.
2. **Isolate.** Create a worktree on a new branch `ticket/<short-slug>` from the up-to-date default branch. Install dependencies there if the repo needs them. Done when `git status` in the worktree is clean.
3. **Find the levers and record the baseline.** Read `AGENTS.md` and the package manifest or `Makefile` for the typecheck, lint, test, and verify commands. Run each at the base, in the worktree itself, using the full test command rather than a quick subset; a fresh worktree lacks untracked build output the main checkout may have, so a baseline taken elsewhere does not count. Record the exit code and any failures. Done when every gate has a recorded base result; failures that exist at base are not yours to fix, but must not get worse.
4. **Write the proof first.**
   - Bug: reproduce it as a check (a test, or a verifier check if the repo has one) that fails at base for the reason the ticket describes.
   - Feature: write one check per observable outcome in the ticket, driving the real artifact where a verifier exists.
   Done when every new check fails at base, and you have read each failure message and confirmed it fails for the right reason.
5. **Fix at the root.** Find the first place the system goes wrong and change it there, following the patterns the surrounding code already uses. A guard, retry, catch, or clamp at the symptom is a bandaid unless the triggering state is legitimate. Then search for every other place that does the same thing with the same bad input, by behavior, not by the syntax of the line you changed (other readers of the same value, other callers of the same helper, sibling elements drawn from the same data), and fix those too. Done when the new checks pass.
6. **Run every gate.** Re-run all commands from step 3. Done when each passes, or fails exactly as it did at base.
7. **Prove the proof.** Revert the source change (keep the new checks) in a scratch copy and re-run the new checks. Done when they fail again; restore the change.
8. **Review loop.** Start a subagent that has not seen your reasoning. Give it the ticket, the worktree path, the proof commands, and the path of the installed `proof-review` skill's `SKILL.md` (in the folder beside this skill's), and have it follow that skill and return its report. For each finding:
   - a defect within the ticket (wrong behavior, a check that misses a breakage, the same bug elsewhere in the touched code): fix it by repeating steps 4 to 7 for it, new checks first;
   - outside the ticket: record it as a follow-up ticket, one sentence each, and do not fix it.
   Then start a new reviewer subagent on the updated change. Done when a review approves, or after three reviews, with the remaining findings listed.
9. **Commit only if asked.** If the user asked for commits or a pull request, commit on the ticket branch with a message that states the change and its proof command. Otherwise leave the changes uncommitted in the worktree.

## Outputs

- The worktree path and branch.
- A report:
  - **Change:** one or two sentences, and the files touched.
  - **Root cause** (bugs): where the system first went wrong, as `file:line`.
  - **Assumptions:** each default chosen in step 1.
  - **Proof:** the exact commands, each with its result at base and at the branch head.
  - **Review:** the number of rounds, the final verdict, and each finding with what was done about it.
  - **Follow-up tickets:** findings outside this ticket, one sentence each.
  - **Not verified:** anything the checks do not cover, and why.

## Stop conditions

- A decision is the human's (step 1): ask and wait.
- The fix needs an irreversible or outward-facing action (data migration on a shared database, deploy, a message to people): stop and ask.
- The change grows beyond the ticket (a refactor of shared code, a second feature): record it as a follow-up ticket instead of building it.
- Three reviews have run without approval: hand back with the remaining findings; do not keep iterating.

## Failure handling

- A check cannot be written because the artifact cannot be driven (no test runner, no verifier, the app needs secrets): say so, suggest `make-verifier`, and report the change as not verified rather than verified by reading.
- Two fixes fail on the same assumption: stop changing code and test the assumption directly.
- A gate was already failing at base: report it with its base output; do not fix it inside this ticket.

## Must not

- Edit outside the worktree.
- Weaken, skip, or delete an existing check to make a gate pass.
- Report a check as passing without its command and output.
- Hand back before the review loop has run, or present your own judgment as the review.
- Ask the user to steer between review rounds; decide within the ticket, and hand back only what is theirs (step 1) or out of scope.
- Approve, mark done, or claim Docket review of the work. With Docket attached, evidence goes into the Ticket through Docket's own commands.
