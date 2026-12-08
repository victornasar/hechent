---
name: ban-patterns
description: "Find agent escape hatches (justifying comments, banned APIs, timer/retry patches), delete the comments, and encode bans as lints or checks whose messages name the allowed path. Use when agents paper over architecture with workarounds or when asked to ban a pattern."
disable-model-invocation: true
---

# Ban patterns

Make a class of wrong code fail a check, and remove the comments that used to excuse it, so the next agent hits a red gate instead of a stale warning.

## When to use

- The user asks to ban an API, pattern, or workaround class.
- Agents keep shipping timers, retries, swallow-error guards, or "do not remove" comments that paper over a real clash.
- A correction was given in chat and should become structure, not another AGENTS.md line.

Not for:

- One instance fix with no class to ban: fix the root cause with `run-ticket`, then `reflect` if a check is still needed.
- Import direction across layers: use `harden-boundaries`.
- Bulk audit of AGENTS.md: use `prose-to-checks`.

## Inputs

- A repository and the pattern to ban (API name, call shape, comment class, or "find what agents are using as escape hatches").
- The repo's lint or test command that can host a new rule.

## Procedure

1. **Pin the pattern.** Write one sentence: the banned shape, why it is wrong, and the allowed replacement. Search the tree for current hits (`rg`, AST, or the linter's own query). Done when you have the sentence and a hit list with `file:line`.
2. **Delete justifying comments.** Remove comments that explain the workaround, warn the next agent, or restate what the code does for that pattern. Keep only what a tool or license requires (license header, generated-file marker). Done when those comments are gone from the hit list paths.
3. **Encode the ban.** Prefer in order: type/API surface that removes the call, a lint rule, a custom check script, a test that fails when the pattern appears. The failure text must name the banned shape and the allowed path from step 1. Done when the check runs in the normal gate command.
4. **Prove it.** In a scratch worktree, reintroduce one minimal violation and run the check. Done when it fails on that violation and passes on the clean tree.
5. **Fix or quarantine existing hits.** For each remaining hit in the main tree: replace with the allowed path, or if the human must decide, list it and stop before weakening the ban. Done when the clean tree passes with the ban on, or the open hits are listed for the human.
6. **Point agents.** One `AGENTS.md` line naming the check command and the ban sentence. Done when the line is present.
7. **Report.** Pattern sentence, hit count before/after, check command, proven violation, open hits left for the human.

## Outputs

- The ban check in the repo's tooling.
- Comment deletions and any allowed-path fixes you made.
- The report from step 7.

## Stop conditions

- The human has not approved the allowed replacement when more than one exists: stop after step 1 with options.
- Existing hits need a product decision to remove: leave the ban proven in scratch, list hits, and stop.

## Failure handling

- The pattern is only enforceable at runtime: write a verifier or test assertion instead of a lint; say so.
- A check cannot be made to fail on a planted violation: rewrite it; never keep an unproven ban.

## Must not

- Ship a comment or AGENTS.md line as the only control.
- Ban a symptom while leaving the wrong API reachable with no check.
- Copy pstack's `/no-comments` skill text; encode the ban, do not roleplay a reviewer.
- Commit.
