---
name: delete-dead
description: "Remove or quarantine dead and legacy surfaces agents still copy; leave a check that fails if they are used again. Use when unused exports, routes, or scripts pollute the codebase agents treat as examples."
disable-model-invocation: true
---

# Delete dead

Shrink what agents can copy. Delete dead or legacy entrypoints, or quarantine them behind a check, so the next run starts from a cleaner input.

## When to use

- The user asks to delete dead code, unused exports, legacy scripts, or surfaces agents should not copy.
- History or search shows APIs with no callers that still look "established."

Not for:

- Replacing an old API that still has callers: use `single-path`.
- Live wrappers/exports that still have callers but should shrink: use `shrink-surface`.
- Banning a live escape hatch: use `ban-patterns`.
- General tidy without proof of deadness.

## Inputs

- A repository. Optionally a path, package, or "what agents keep touching."
- Tools to prove no callers (search, typecheck, test, bundle).

## Procedure

1. **Candidate list.** Find likely dead surfaces: unused exports, unreachable routes, scripts not in CI or docs, deprecated folders, `*_old` / `legacy` names. Prefer what agents have imported or mirrored recently if transcript or git history shows it. Done when each candidate has a one-line reason.
2. **Prove dead or not.** For each: search callers, run typecheck/tests after temporary removal in a scratch worktree, or show the only references are tests for the dead thing itself. Done when each candidate is **dead**, **live**, or **unknown** (e.g. published public API).
3. **Delete the dead.** Remove source, tests that only existed for it, and docs that point at it. Done when the clean tree's gates pass.
4. **Quarantine unknowns the human wants gone.** If something must stay for externals but agents must not use it: move behind a clearly internal path and add a check that fails on new in-repo callers. Done when the check is proven in scratch.
5. **Encode "stay dead".** Where useful, add a lint or test that fails if a deleted module path or symbol name returns. Done when at least the highest-risk deletion has such a check, or you record why a check is impossible (fully removed path with no stable name).
6. **Point agents.** One `AGENTS.md` line only if a quarantine check exists; otherwise no new prose. Done when accurate.
7. **Report.** Table: candidate, verdict, action, proof, stay-dead check (yes/no).

## Outputs

- Deletions and any quarantine checks.
- The report from step 7.

## Stop conditions

- Public package exports with unknown external callers: list them; do not delete without human approval.
- More than about fifteen dead candidates: do the agent-copied and recently touched first; list the rest.

## Failure handling

- Removal breaks gates: it was not dead. Restore, mark live, move on.
- "Dead" only by dynamic import you cannot see: mark unknown; ask before delete.

## Must not

- Delete live callers' dependencies to force a compile.
- Replace deletion with a justifying comment ("legacy, do not use") as the only control.
- Commit.
