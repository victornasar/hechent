---
name: prose-to-checks
description: Audit the agent-facing prose in a repository (AGENTS.md, CLAUDE.md, rules, skills, design docs), turn every rule a tool can enforce into a lint, type, or test proven to catch a violation, and propose deleting the prose those checks replace. Use when asked to cut instruction text, enforce written conventions, or audit what agents are told.
disable-model-invocation: true
---

# Prose to checks

Shrink what agents must read by moving every enforceable rule into a check that fails on violation, leaving only judgment that no tool can make.

## When to use

- The user asks to audit or cut agent instructions, enforce written conventions, or replace docs with checks.

Not for:

- Writing new documentation.
- Product or user-facing docs (README sections for humans, API references), except where they also instruct agents.

## Inputs

- A repository. The prose in scope, by default: `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, `.github/copilot-instructions.md`, installed project skills, and docs those files tell agents to read.

## Procedure

1. **Inventory.** List each file in scope with its byte size (`wc -c`). Done when the list is complete and totalled.
2. **Classify every claim.** Split each file into claims (one rule or fact each) and label each:
   - **Restates the code:** the code or its types already say it. Candidate to delete.
   - **Enforceable:** a tool can decide it (file locations, naming, banned imports or APIs, required tests, formatting, dependency direction, schema shape). Candidate to convert.
   - **Stale:** contradicted by the current code. Show the contradiction (`file:line`).
   - **Judgment:** needs reasoning a tool cannot do. Candidate to keep, if short.
   Done when every claim has a label and, for the first three, the evidence.
3. **Convert the enforceable claims.** For each, prefer in order: a type constraint, a rule in the linter the repo already runs, a test, a small script wired into the existing check or test command. Done when each check runs in the repo's normal command.
4. **Prove each check.** Make a minimal violation of the rule in a scratch copy and run the check. Done when every check fails on its violation and passes on the clean tree.
5. **Run the gates.** Done when the repo's typecheck, lint, and test commands pass, or fail only as they did before.
6. **Propose the cuts.** Prepare the edit that deletes the converted, restating, and stale claims, and tightens the judgment claims that remain. Show it with the before and after byte totals. Done when the user has approved or rejected it; apply only what they approve.

## Outputs

- The new checks, inside the repo's existing tooling.
- A table: claim, label, evidence or new check, violation used to prove the check.
- Bytes of agent-facing prose before and after (after only counts approved cuts).
- Claims kept as judgment, listed, so the user can decide whether to test them with an ablation (the same tasks run with and without the text).

## Stop conditions

- A rule would need a new tool the repo does not use: propose it with its cost and stop for that rule.
- The user rejects the cuts: keep the checks, report the prose as still in place.

## Failure handling

- A check cannot be made to fail on a violation: it does not enforce the rule. Fix or drop it.
- The current code already violates a rule: report the violations; the user decides whether the rule or the code is wrong. Do not fix the code in this skill.

## Must not

- Delete or rewrite prose without the user's approval.
- Keep a check that was not seen failing on a violation.
- Add new prose to explain a check; the check's failure message is the explanation.
- Commit.
