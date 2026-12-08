---
name: shrink-surface
description: "Collapse live but unnecessary indirection: one-caller wrappers, extra layers, and over-wide exports; leave a check that fails if a removed pattern returns. Use when agents drown in pass-through modules or sprawling public APIs."
disable-model-invocation: true
---

# Shrink surface

Reduce what agents must read and call. Delete or inline one-caller wrappers, collapse needless layers, and narrow exports that are wider than any caller needs — with a check so the bloat cannot return unnoticed.

## When to use

- The user asks to reduce indirection, delete pass-through helpers, or narrow a public API that is still in use.
- Agents keep editing wrapper files that only forward to one callee, or import from barrel files that re-export everything.

Not for:

- Symbols with **no** callers: use `delete-dead` (prove dead, then remove).
- Old API still called while a new one exists: use `single-path`.
- Banning a dangerous call shape: use `ban-patterns`.
- Layer import *direction* between folders: use `harden-boundaries`.

## Inputs

- A repository and a scope (package, folder, or "the wrappers around X").
- Call-graph evidence (search, typecheck, tests). Prefer tools the repo already has.

## Good and bad decisions

| Bad | Good |
|---|---|
| `getUser` → `fetchUser` → `loadUser` each with one caller | Inline to the one real function; delete the wrappers |
| `index.ts` re-exports 40 symbols so agents import the barrel | Export only what external packages need; deep-import internals stay internal |
| New "service" layer that only calls one function in the layer below | Call the lower function directly; no new folder |
| Keep a facade "for future flexibility" with no second implementation | Delete until a second implementation exists |

## Procedure

1. **Measure the surface.** Count in scope: public exports, files that only re-export or forward once, and average call depth for the hot path. Record the numbers. Done when before-counts are written.
2. **List shrink candidates.** One-caller wrappers, barrels that re-export unused names, folders whose only job is pass-through. Done when each candidate has caller count and `file:line`.
3. **Shrink.** Inline or delete wrappers; narrow exports to names that have out-of-module callers; collapse a pass-through folder into its parent if conventions allow. Match existing module style — no new packaging tool. Done when gates pass on the clean tree.
4. **Encode stay-shrunk.** Add a lint or test that fails if a deleted wrapper file path returns, or if a forbidden barrel re-export list grows past an allowlist you wrote beside the check. Prefer the repo's eslint/knip/ts-prune/custom script already in CI. Done when the check runs in normal gates.
5. **Prove it.** In a scratch worktree, restore one deleted wrapper or a banned re-export and run the check. Done when it fails; clean tree passes.
6. **Point agents.** One `AGENTS.md` line only if an allowlist or ban path exists; name the check. Done when accurate.
7. **Report.** Before/after export and wrapper counts, deletions, check command, proven violation.

## Outputs

- Smaller surface in source, stay-shrunk check, report with counts.

## Stop conditions

- Shrinking a published package export: stop and ask before removing public names.
- Candidate is the only seam for a real second implementation already planned: leave it; list as kept with reason.

## Failure handling

- Inlining breaks a mocking seam tests rely on: keep one seam, delete the rest; do not add a new abstraction layer.
- knip/ts-prune unavailable: use `rg` + a small script on the existing test command; do not add a dependency unless the human asks.

## Must not

- Delete dead code without proving no callers — that is `delete-dead`.
- Replace wrappers with a new "clean architecture" folder tree.
- Commit.
