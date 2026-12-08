---
name: maintain-formal-verifier
description: "Re-sync a repo's formal check with the code after relevant commits: update model/harness/properties, rerun, and label each failure as drift or a product bug. Use after merges that touched verified code, or when asked if the model is still true."
disable-model-invocation: true
---

# Maintain formal verifier

Keep an existing formal check honest as the code moves. Distinguish verification drift from product bugs; do not silence a real counterexample by weakening the property unless the user asks to change the claim.

## When to use

- The user asks whether the formal model/proof still matches the code, or to refresh formal verification after merges.
- Commits touched files named in the formal check's coverage or `AGENTS.md` line since the last sync commit.

Not for:

- No formal check yet: use `make-formal-verifier`.
- Runtime app journeys: use `maintain-verifier`.
- Drawing charts for humans: use `statechart` after the check is green or findings are known.
- Fixing a confirmed product bug: report it; fix with `run-ticket` if asked.

## Inputs

- A repository with a formal entry command (named in `AGENTS.md` or next to the model/proof assets).
- The last sync commit if recorded; otherwise `git log` on the formal assets and covered source.

## Procedure

1. **Run the formal command at `HEAD`.** Record pass/fail and any counterexample. Done when the raw output is saved.
2. **List code that moved.** `git log` / `git diff` from sync commit (or last formal edit) to `HEAD` on covered paths. Done when each touching commit is listed with a one-line summary.
3. **Reconcile the artifact.** Update model steps, harness, bounds, or properties so they still name real code steps and `file:line`. Prefer fidelity to current code over preserving an old green. Done when a reviewer can open the covered files and see the same steps.
4. **Rerun.** Done when you have a new pass/fail.
5. **Label each failure.** **Drift:** the check described old code or a wrong property — fix the check, then mutation-prove it again (break the property in scratch; command must catch it). **Bug:** current code violates a still-correct property — leave the failure, report the counterexample in product terms; do not weaken the property to match the bug. Done when every failure is labelled.
6. **Advance sync.** If the check passes (or only open bugs remain by agreement), record the new sync commit in the formal metadata / `AGENTS.md` line. Done when the pointer matches `HEAD` of the reconciled artifact.
7. **Report.** Commits reviewed; drift fixes; bugs with counterexamples; mutation proof for updated checks; sync commit; suggest `statechart` for operator-facing charts.

## Outputs

- Updated formal assets and sync pointer when drift was fixed.
- The report from step 7.

## Stop conditions

- Formal command will not run (missing tool): stop after naming install needs.
- Diff is huge: reconcile the hottest covered module first; list the rest as unchecked.

## Failure handling

- Cannot tell drift from bug: present both readings with evidence; ask the user.
- Mutation proof fails to catch a planted break: the check is hollow; fix before advancing sync.

## Must not

- Change product code to make the formal check pass unless the user asks.
- Quietly weaken the property to hide a counterexample.
- Leave an updated check never seen failing.
- Commit.
