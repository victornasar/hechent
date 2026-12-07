---
name: arena
description: Build two to four working versions of the same change in separate worktrees, each taking a genuinely different approach, prove each against the same checks, and lay them side by side so the user picks by example. Use when the user wants to see options, when a reversible design choice is theirs, or when one attempt would lock in the wrong shape.
disable-model-invocation: true
---

# Arena

Let the user decide a reversible design choice by comparing working results instead of writing a specification.

## When to use

- The user asks to see options, or to try several approaches.
- A reversible decision belongs to the user and is easier to judge by looking at it than by describing it (a screen, an API shape, a data model).

Not for:

- Irreversible or outward-facing choices: ask the user directly.
- Choices the repository already settles: follow the repository.
- Small changes where versions would differ trivially: just build one.

## Inputs

- A brief: the ticket or goal, and its observable outcomes.
- The number of versions (default three) and, if the user has them, the directions to try.
- A repository with its gates (typecheck, tests, verifier).

## Procedure

1. **Write the shared checks.** Turn the brief's outcomes into checks every version must pass, in the repo's tests or verifier, on the base. Done when each check fails at base for the right reason.
2. **Name the directions.** Choose one per version that differ in a way the user would care about (layout, flow, data model, scope), each in one sentence. Done when no two directions describe the same result.
3. **Build the versions.** Start one subagent per direction, each in its own worktree on branch `arena/<slug>-<n>`, each given the brief, the shared checks, its direction, and the repo's gates. Done when every version reports.
4. **Prove each version.** In each worktree, run the shared checks and every gate yourself. Done when each version has recorded results; a version that fails a gate is shown as failed, not hidden.
5. **Lay them side by side.** For each version: its direction, its check results, its diff size, and how to see it (a screenshot or recorded output of the running artifact for user-facing work; a short code excerpt for an API). Note what each does better and worse. Done when the comparison fits on one screen.
6. **Act on the choice.** If the user picks one, keep that branch and remove the others. If they want parts of several, take the picked version as the base and port each named part, re-running the checks after each. Done when one branch remains and its checks pass.

## Outputs

- One branch per version, then one after the choice.
- The comparison (step 5) and your recommendation with one reason.

## Stop conditions

- The versions converge on the same result: report that the choice did not matter, keep the simplest, and stop.
- Building more than one version would exceed the user's stated budget: build one and say why.

## Failure handling

- A version cannot pass the shared checks: show it as failed with its output; do not fix it into another version's shape.
- The shared checks cannot be written (no way to drive the artifact): suggest `make-verifier` first, or compare on screenshots and say the versions are unverified.

## Must not

- Pick for the user when the decision is theirs; recommend instead.
- Merge, push, or delete the user's branches other than `arena/*` ones this skill created.
- Commit to the default branch.
