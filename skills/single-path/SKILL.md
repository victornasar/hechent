---
name: single-path
description: "Collapse dual ways to do one job: migrate callers to the new API and delete the old one, with a check that fails if the legacy path is used. Use when old and new APIs coexist or agents keep calling the wrong twin."
disable-model-invocation: true
---

# Single path

Leave one way to do the job. Migrate every caller to it, delete the legacy path in the same wave, and encode a check so the old path cannot quietly return.

## When to use

- The user asks to finish an API migration, delete a compatibility shim, or make "one way" to do something.
- Old and new APIs, flags, or entrypoints both work and agents pick the wrong one.

Not for:

- Banning an escape-hatch call with no replacement migration: use `ban-patterns`.
- Dead code with no replacement twin: use `delete-dead`.
- Narrowing live exports or deleting one-caller wrappers: use `shrink-surface`.
- Folder import rules: use `harden-boundaries`.

## Inputs

- A repository and the dual path (old symbol/route vs new). If only the mess is named, find the pair and confirm which side stays.
- The repo's lint or test command for a new check.

## Procedure

1. **Name both paths.** Old: symbols, routes, or flags. New: the single replacement. One sentence for the allowed way. Done when both are listed with `file:line` and the human has confirmed which stays (or the new one is already designated in code/docs).
2. **Find every caller.** Search references to the old path (and dynamic names). Done when the caller list is complete or explicitly bounded (package, app).
3. **Migrate in one wave.** Point every in-scope caller at the new path. Update tests to the new contract; delete tests that only protect the old implementation. Done when nothing in scope still references the old path.
4. **Delete the old path.** Remove the legacy export, route, shim, or flag. Do not leave a deprecated alias "for later." Done when the old symbol is gone or unexported from the public surface.
5. **Encode the ban.** Add a lint, import forbid, or test that fails if the old module path, symbol name, or route reappears. Failure text names the new path. Done when the check runs in the normal gates.
6. **Prove it.** In a scratch worktree, reintroduce a minimal call or export of the old path and run the check. Done when it fails, and the clean tree passes gates.
7. **Point agents.** One `AGENTS.md` line: old name → new name, plus the check command. Done when the line is present.
8. **Report.** Old path, new path, callers migrated, check command, proven violation.

## Outputs

- Migrated callers, deleted legacy surface, and the ban check.
- The report from step 8.

## Stop conditions

- Out-of-repo or unknown callers (published package): stop after listing them; ask before breaking the public API.
- More than one "new" candidate: stop after step 1 until the human picks.

## Failure handling

- A caller cannot move without a product decision: list it, do not keep the old path for everyone else; ask.
- The ban check cannot be made to fail: rewrite it; never keep an unproven ban.

## Must not

- Leave a deprecated alias beside the new API.
- Migrate only some callers and call it done.
- Commit.
