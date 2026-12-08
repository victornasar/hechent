---
name: isolate-state
description: "Split shared mutable state so concurrent writers each own a file, key, or branch; leave a check that fails if they share again. Use when agents or workers clobber the same state.json, lock, or branch."
disable-model-invocation: true
---

# Isolate state

Stop concurrent actors from writing the same mutable surface. Give each writer its own file, key, or branch, merge only where state is read, and encode a check so sharing cannot creep back.

## When to use

- Two or more agents, jobs, or workers write the same file, DB key, git branch, or in-memory object and clobber each other.
- The user asks to stop sharing `state.json`, a lock file, or a "coordination" blob that multiple writers update.

Not for:

- Layer/folder import direction: use `harden-boundaries`.
- Illegal domain *values* at a boundary: use `shape-types`.
- Which module may mutate a domain concept in ordinary single-process code: use `one-owner`.
- Dual public APIs: use `single-path`.
- Dead unused files: use `delete-dead`.

## Inputs

- A repository and the shared surface (path, key pattern, or branch naming). If unnamed, find the hottest shared write target and confirm.
- The repo's test or lint command for a new check.

## Good and bad decisions

| Bad | Good |
|---|---|
| Two workers append fields into one `state.json` | Each worker writes `state/<id>.json`; a reader merges |
| Parallel agents push to the same branch | One worktree/branch per agent; integrate at merge |
| A global mutex file "for simplicity" while writers still edit shared content | Separate outputs; mutex only if a single shared writer is a proven invariant |
| Serialize everything through one queue without measuring contention | Default to isolation; add a shared writer only when the human confirms one owner is required |

## Procedure

1. **Name the actors and the surface.** List who writes, what they write, and the shared path/key/branch. Done when each writer and the contested surface have `file:line` or a concrete path.
2. **Decide isolation shape.** Prefer in order: per-actor file or directory, per-actor key prefix, per-actor branch/worktree, then a single shared writer only if the human says one shared object is an invariant. Done when the shape is written in one sentence.
3. **Split writes.** Move each writer's durable output to its own surface. Update readers to merge or select at read time. Done when no two writers update the same mutable path/key in the happy path.
4. **Encode the ban.** Add a test or script that fails if more than one writer module (or path pattern) opens the old shared surface for write, or if a forbidden shared path is reintroduced. Use the repo's existing test runner or a tiny script on the existing gate — no new framework. Failure text names the per-actor path pattern. Done when the check runs in normal gates.
5. **Prove it.** In a scratch worktree, restore a dual-writer write to the shared surface and run the check. Done when it fails; clean tree passes.
6. **Point agents.** One `AGENTS.md` line: shared surface forbidden; per-actor pattern; check command. Done when accurate.
7. **Report.** Actors, old surface, new layout, check command, proven violation.

## Outputs

- Split write paths and the ban check.
- The report from step 7.

## Stop conditions

- The human requires one shared writer as an invariant: document that owner, skip isolation, and optionally hand off to `one-owner` for the write API.
- More than a handful of shared surfaces: fix the one that agents hit most; list the rest.

## Failure handling

- Split breaks a reader that assumed one file: update the reader in the same change; do not leave dual formats without a check.
- Check cannot detect dynamic paths: constrain writers to a directory prefix the check can list.

## Must not

- Add a distributed lock framework when per-file outputs would do.
- Leave the shared file "deprecated" with comments only.
- Commit.
