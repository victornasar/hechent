---
name: harden-boundaries
description: "Encode layer or folder boundaries as import/dependency checks so illegal cross-wiring fails in CI. Use when agents import across process or layer lines, or when asked to lock architecture boundaries."
disable-model-invocation: true
---

# Harden boundaries

Leave the repository with named layers or folders and a check that fails when code depends the wrong way across them, so agents cannot wire the wrong surface into the wrong place.

## When to use

- The user asks to lock architecture boundaries, folder rules, or layer import direction.
- Agents keep importing across a process, package, or layer line the human treats as real.

Not for:

- One illegal import to fix once: fix it and stop.
- Shared mutable files between concurrent writers: use `isolate-state`.
- Runtime proof of a feature: use `make-verifier`.
- Turning AGENTS.md prose into checks in general: use `prose-to-checks`.

## Inputs

- A repository with a clear or proposed layer map (folders, packages, or processes). If the human has not named layers, derive candidates from the tree and confirm before encoding.
- The repo's lint, type, or test entry command where a new check can run.

## Procedure

1. **Name the layers.** List each layer with its path(s) and what may depend on it. Prefer the human's names; otherwise propose from directory layout and existing docs, and get a yes/no on the map before writing checks. Done when every in-scope path belongs to one layer or is marked exempt with a reason.
2. **Pick the enforcement tool.** Prefer what the repo already runs: dependency-cruiser, eslint `import/no-restricted-paths`, Nx/pnpm boundaries, custom script in CI, or a small Python/Node check. Done when you know the exact command that will fail on a bad import.
3. **Encode the edges.** Write rules for the allowed direction only. Failure messages must name the from-layer, to-layer, and the allowed path. Done when each restricted edge has a rule.
4. **Prove each rule.** In a scratch worktree, add one illegal import or dependency per rule and run the check. Done when every rule has been seen failing once and the clean tree still passes the same command.
5. **Wire it in.** Add the check to the repo's normal lint/test/CI path if it is not already there. Add one `AGENTS.md` line naming the command and the layer map location. Done when a fresh run of the normal gates includes the boundary check.
6. **Report.** Table: layer, paths, allowed dependents, check command, violation that was proven.

## Outputs

- Boundary rules and any map file next to the check.
- The gate command that runs them, and the `AGENTS.md` pointer.
- The proof table from step 6.

## Stop conditions

- The human rejects the proposed layer map: stop after step 1 with the proposal; do not invent rules.
- More than about eight layers: encode the two or three edges agents violate most; list the rest as uncovered.

## Failure handling

- No package or lint tooling: add the smallest script that walks imports for this language and wire it into CI; do not invent a second package manager.
- A rule cannot be made to fail: the rule is wrong or the edge is already impossible. Fix or drop it; never keep an unproven rule.

## Must not

- Encode a "boundary" that only exists as a comment or AGENTS.md line with no failing check.
- Leave justifying comments that restate the rule; the check message is the control.
- Commit.
