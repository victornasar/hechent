---
name: run-ticket
description: Turn one ticket into a finished, reviewed change with proof. Checks written first and seen failing, root-cause fix, every gate green, then fresh-context review until approved. Prefer speed — work on a branch in the current checkout by default; isolate with a worktree only when it matters. Use when the user hands over a ticket, issue, or bug report and asks for it to be done.
disable-model-invocation: true
---

# Run ticket

Turn one ticket into a reviewed branch whose diff does what the ticket asks, with the commands that prove it. The user receives finished work and a proof to re-run, not a draft to steer.

Optimize for **speed + high quality**. Do the minimum ceremony that still guarantees the change is correct and does not regress.

## When to use

- The user gives a ticket, issue, bug report, or one-paragraph request and asks for it to be done.

Not for:

- A rough idea whose goal is unclear: ask the user to run `restate` first.
- A contested design choice the user wants options for: suggest `arena`.
- Several dependent tickets at once: run them one at a time, in dependency order.
- An approved queue while the user is away: use `unattended-run`.

## Inputs

- The ticket text, or a path or issue number to read it from.
- A repository with a default branch.

## Procedure

1. **Read the ticket and sort what it leaves open.**  
   List each open point as:
   - settled by the repo (look it up),
   - yours (reversible, a sensible default exists — choose it and record it as an assumption),
   - or the human's (irreversible, outward-facing, or no defensible default).  
   Done when no point is unsorted. If any point is the human's, ask those questions together, each with a recommendation, and wait.

2. **Branch. Isolate only when it matters.**  
   Create a new branch `ticket/<short-slug>` from the up-to-date default branch **in the current checkout**.  
   Use a worktree **only** when at least one of these is true:
   - the change touches shared infrastructure, build system, migrations, or other high-blast-radius code,
   - you need the main working tree to stay usable for other concurrent work,
   - the user explicitly requested isolation.  
   Install dependencies only if the repo requires it for the gates you will run.  
   Done when `git status` is clean on the ticket branch.

3. **Find the levers and record the baseline.**  
   Read `AGENTS.md` and the package manifest or `Makefile` for typecheck, lint, test, and verify commands.  
   Run the relevant gates at the base on the ticket branch. Prefer the smallest set that still covers the change (file-scoped or package-scoped tests when the repo supports them); fall back to the full suite only when necessary.  
   Record exit code and any failures. Failures that already exist at base are not yours to fix, but must not get worse.

4. **Write the proof first.**  
   - Bug: reproduce it as a check (test or verifier) that fails at base for the reason the ticket describes.  
   - Feature: write one check per observable outcome in the ticket, driving the real artifact where a verifier exists.  
   Done when every new check fails at base and you have confirmed each failure message is for the right reason.

5. **Fix at the root.**  
   Find the first place the system goes wrong and change it there, following the patterns the surrounding code already uses. A guard, retry, catch, or clamp at the symptom is a bandaid unless the triggering state is legitimate.  
   Then search for every other place that does the same thing with the same bad input (by behavior, not by the syntax of the line you changed) and fix those too.  
   Done when the new checks pass.

6. **Run every relevant gate.**  
   Re-run the commands from step 3. Done when each passes, or fails exactly as it did at base.

7. **Prove the proof.**  
   Temporarily revert the source change (keep the new checks) and re-run the new checks. Done when they fail again; then restore the change.

8. **Review loop.**  
   Start a subagent that has not seen your reasoning. Give it the ticket, the working path, the proof commands, and the path of the installed `proof-review` skill's `SKILL.md`, and have it follow that skill and return its report.  
   For each finding:
   - defect within the ticket (wrong behavior, check that misses a breakage, same bug elsewhere in the touched code): fix it by repeating steps 4–7, new checks first;
   - outside the ticket: record it as a follow-up ticket (one sentence) and do not fix it.  
   Then start a new reviewer subagent on the updated change.  
   Done when a review approves, or after three reviews, with remaining findings listed.

9. **Commit only if asked.**  
   If the user asked for commits or a pull request, commit on the ticket branch with a message that states the change and its proof command. Otherwise leave the changes uncommitted.

## Outputs

- Branch name (and worktree path only if one was used).
- Report:
  - **Change:** one or two sentences + files touched.
  - **Root cause** (bugs): where the system first went wrong, as `file:line`.
  - **Assumptions:** each default chosen in step 1.
  - **Isolation:** whether a worktree was used and why.
  - **Proof:** exact commands with result at base and at branch head.
  - **Review:** number of rounds, final verdict, each finding and what was done.
  - **Follow-up tickets:** findings outside this ticket, one sentence each.
  - **Not verified:** anything the checks do not cover, and why.

## Stop conditions

- A decision is the human's (step 1): ask and wait.
- The fix needs an irreversible or outward-facing action (shared DB migration, deploy, message to people): stop and ask.
- The change grows beyond the ticket (shared-code refactor, second feature): record as follow-up instead of building it.
- Three reviews without approval: hand back with remaining findings; do not keep iterating.

## Failure handling

- A check cannot be written because the artifact cannot be driven: say so, suggest `make-verifier`, and report the change as not verified.
- Two fixes fail on the same assumption: stop changing code and test the assumption directly.
- A gate was already failing at base: report it with its base output; do not fix it inside this ticket.

## Must not

- Default to a worktree. Isolate only when the conditions in step 2 are met.
- Edit outside the ticket branch / worktree.
- Weaken, skip, or delete an existing check to make a gate pass.
- Report a check as passing without its command and output.
- Hand back before the review loop has run, or present your own judgment as the review.
- Ask the user to steer between review rounds; decide within the ticket, and hand back only what is theirs or out of scope.
- Present the work as Done without the proof report.
