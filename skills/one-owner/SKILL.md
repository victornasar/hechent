---
name: one-owner
description: "Give one state concept a single write owner module; route mutations through it and fail checks if writes scatter. Use when the same data is updated from many files and agents add yet another writer."
disable-model-invocation: true
---

# One owner

Make one module (or type) the only place allowed to mutate a named state concept. Callers ask that owner; a check fails when a second writer appears.

## When to use

- The same entity or store is written from many modules and bugs come from missed updates.
- The user asks for a single owner for cart, session, config, ledger, or similar state.
- Agents keep adding `saveX` / `setY` helpers in new files instead of extending the existing writer.

Not for:

- Concurrent agents sharing one **file/key/branch**: use `isolate-state` first.
- Making illegal **values** unrepresentable: use `shape-types`.
- Folder import rules: use `harden-boundaries`.
- Collapsing two public APIs: use `single-path`.
- Retry safety of one command: use `make-idempotent`.

## Inputs

- A repository and the state concept to own (named by the user, or the hottest multi-writer data you find and confirm).
- The repo's lint or test command.

## Good and bad decisions

| Bad | Good |
|---|---|
| UI, API route, and job each write `orders` rows differently | `orders` package owns writes; UI/API/job call its functions |
| "Just patch the field here" in a random helper | Extend the owner’s API; no direct table/file writes outside it |
| Repositories + services + stores all mutating the same model | One write API; reads may stay widespread |
| God-object owner for unrelated concepts | One owner **per concept**; do not merge carts and auth into one module |

## Procedure

1. **Name the concept and today’s writers.** Search assignments, updates, and persistence calls. List every write site with `file:line`. Done when the human agrees the concept boundary (or you confirmed the obvious single name).
2. **Choose the owner.** Prefer an existing module that already does most writes. Only create a new file if none fits — same folder conventions as neighbors. Done when the owner path and its write API (function names) are listed.
3. **Route writes.** Move or wrap scattered mutations so all writes go through the owner. Keep reads where they are unless a write leaked into a read helper. Done when search shows no in-scope writes outside the owner (except tests that go through the owner or a documented test seam).
4. **Encode the ban.** Prefer in order: visibility (non-exported persistence), lint `no-restricted-imports` on the raw store/DB module except from the owner path, or a test that fails if a second file imports the write primitive. Failure text names the owner module. Done when the check is on the normal gate.
5. **Prove it.** In a scratch worktree, add a write outside the owner and run the check. Done when it fails; clean tree passes.
6. **Point agents.** One `AGENTS.md` line: concept → owner module → check command. Done when symbols are real.
7. **Report.** Concept, owner, writers migrated, check command, proven violation.

## Outputs

- Owner write API, migrated callers, ban check, report.

## Stop conditions

- Writers disagree on what the concept includes: stop after step 1 and ask.
- More than one persistence technology for the same concept with no single seam: carve the smallest owner for the hottest path; list the rest.

## Failure handling

- Framework requires writes in generated files: own the wrapper those files call; restrict the raw client import to the owner with lint.
- Check too broad (blocks legitimate reads): restrict to write symbols or mutating imports only.

## Must not

- Create a new framework or DI container for ownership.
- Merge unrelated state into one owner to "simplify."
- Use comments alone to forbid scattered writes.
- Commit.
