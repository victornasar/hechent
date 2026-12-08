---
name: shape-types
description: "At a hot domain boundary, make illegal states unrepresentable with types, brands, or parse-at-boundary, and prove a bad value fails typecheck or parse. Use before cross-boundary logic sprawls, or when asked to lock a domain model in types."
disable-model-invocation: true
---

# Shape types

Leave a domain boundary where bad data cannot compile or cannot pass the parser, so agents stop threading optional flags and stringly unions through the core.

## When to use

- The user asks to model a domain in types, brand IDs, or parse-at-boundary.
- New logic keeps branching on the same shape assumptions across files.
- A boundary (HTTP, DB, CLI, IPC) accepts values the core should never see raw.

Not for:

- Folder import rules: use `harden-boundaries`.
- Banning a call pattern: use `ban-patterns`.
- Single write owner for a concept (mutation routing): use `one-owner`.
- Property tests for a known bug class: use `bugs-to-tests`. Model checking / proofs: use `make-formal-verifier`.

## Inputs

- A repository and the concept or boundary to harden (named by the user, or the hottest duplicated shape you find and confirm).
- A typechecker or tests that can fail on a bad value.

## Procedure

1. **Name the concept.** One canonical term, the legal variants, and the illegal combinations that exist today (search call sites). Done when you can point at `file:line` examples of the illegal form.
2. **Choose the representation.** Prefer in order: a type that cannot express the illegal form, a branded/opaque ID, a parsed value object constructed only at the boundary, a table or enum closed under the variants. Match the language already in the repo. Done when the chosen shape is written down in one short type or constructor signature.
3. **Put the wall at the boundary.** Parse or construct at HTTP/DB/CLI/IPC edges; core code takes the typed value only. Delete or narrow helpers that re-accept the raw form inside. Done when core call sites no longer take the illegal raw type for that concept.
4. **Prove illegal is rejected.** In a scratch worktree, introduce one illegal value (wrong type, missing field, raw string where branded). Done when typecheck or the parse test fails on it, and the clean tree still passes.
5. **Migrate callers in one wave.** Update in-scope callers to the new type; do not leave a parallel legacy constructor without a deadline comment — leave a failing check instead if anything still uses the raw form. Done when the suite passes on the clean tree.
6. **Point agents.** One `AGENTS.md` line naming the type module and the only allowed constructor or parser symbol. Done when the line names the real symbols.
7. **Report.** Concept name, type location, illegal example that fails, callers migrated, any deferred edges.

## Outputs

- The types/parsers in the repo's source layout.
- Proof of the illegal failure and a clean passing run.
- The report from step 7.

## Stop conditions

- The concept spans more than one bounded context with conflicting meanings: stop after step 1 and ask which context to lock first.
- Migrating all callers is a product rewrite: lock the boundary types and the worst core path; list the rest.

## Failure handling

- Untyped language: use a runtime parse that throws/returns error at the boundary plus a test that feeds illegal input; do not fake a type system.
- Proof only fails in the IDE but not in CI: wire the same typecheck command into the gate the repo already runs.

## Must not

- Add a comment forbidding the illegal state while the raw type remains constructible in core.
- Introduce a new framework for one branded ID.
- Leave both old and new constructors without a check that fails on the old path.
- Commit.
