---
name: maintain-verifier
description: "Re-check a repository's verifier and checks against its current code: add checks for features that have none, remove checks for features that are gone, and repair checks that no longer fail when their feature breaks. Use when asked to audit or refresh a verifier or test harness, or after a stretch of feature work."
disable-model-invocation: true
---

# Maintain verifier

Keep a repository's verifier and checks honest as the code moves: every current feature covered, no check for a removed feature, every check still able to fail.

## When to use

- The user asks to audit, refresh, or maintain the verifier or check suite.
- After several feature changes, when the verifier was last updated before them.

Not for:

- A repository with no verifier: use `make-verifier`.
- An existing formal (model/proof/SMT) check that may have drifted: use `maintain-formal-verifier`.
- Fixing product bugs the checks reveal: report them; fix with `run-ticket`.

## Inputs

- A repository with a verifier (an entry command named in `AGENTS.md`, the package manifest, or a `Makefile`).
- Optionally, the commit the verifier was last updated at; otherwise use `git log -1 --format=%h -- <verifier files>`.

## Procedure

1. **Run the verifier at `HEAD`.** Done when each check has a recorded pass or fail. A failing check is either a product bug or a stale check; step 4 decides which.
2. **List current features.** Collect user-visible behaviors from their declarations (routes, commands, exported API, pages, menus), each with `file:line`. Also list what changed since the verifier's last update: `git diff --stat <last>..HEAD`. If a feature map sits beside the verifier, treat it as the vocabulary to update: add, rename, or remove entries to match the code. Done when each feature has a source and the map matches.
3. **Map checks to features.** Mark each feature covered (name the check) or uncovered, and each check live (its feature exists) or orphaned. Every map entry needs a check; every check needs a map entry. Done when nothing is unmapped.
4. **Triage failing checks.** For each, compare the behavior with the declaration and the commit that changed it. If the product changed on purpose, the check is stale: update its expectation. If not, it is a product bug: leave the check failing and report it. Done when each failing check is labelled.
5. **Mutation pass.** For each live check, make a one-line break in the behavior it covers in a scratch worktree and run it, breaking the effect rather than the trigger (the toast still shows, the state does not change). Done when each check is caught or marked hollow; rewrite each hollow check until it is caught. Derive expected values independently of the code under test, not by importing them from it.
6. **Fill and prune.** Write checks for uncovered features (proving each fails once, as in step 5) and delete orphaned checks. Done when the map from step 3 has no uncovered features and no orphans.
7. **Run the verifier again.** Done when every check passes, except those labelled product bugs in step 4.

## Outputs

- One change set to the verifier: added, updated, and removed checks.
- A report: features with their checks, hollow checks found and how each was fixed, stale expectations updated (with the commit that changed the behavior), product bugs found (check name, output), and the final run's output.

## Stop conditions

- The verifier cannot start at `HEAD`: report why and stop.

## Failure handling

- A feature cannot be driven without a product change (no seed hook, fixed port): report the smallest change and ask before making it.
- Cannot tell stale from bug in step 4: report both readings with evidence and let the user decide.

## Must not

- Change product code.
- Update a failing check's expectation to match a behavior nobody chose. That hides the bug.
- Keep a check that was not seen failing.
- Commit.
