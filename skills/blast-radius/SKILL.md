---
name: blast-radius
description: "Before a change ships, find what it could break outside the diff and prove the one fact that makes it safe by running real code. Use when reviewing a small or risky diff, or when asked what else this could break."
disable-model-invocation: true
---

# Blast radius

Judge a change by what it breaks elsewhere. Grep for callers is not enough. Name the one fact the change is safe because of, prove that fact by running code, and report risks you could not clear.

## When to use

- The user asks for blast radius, what else could break, or whether a small diff is safe to merge.
- A change looks local but touches shared libraries, formats, caches, flags, or teardown timing.

Not for:

- Full ticket delivery with its own proof loop: use `run-ticket`.
- Fresh-context review of a change that already has a proof suite: use `proof-review`.
- Building the app verifier: use `make-verifier`.

## Inputs

- A change: branch, PR, or diff against a base.
- The repository and a way to run tests, a short script, or the verifier.

## Procedure

1. **Read the change.** Diff, added/changed/deleted symbols, and behavior that is not obvious from the hunk (implicit contracts, defaults, error paths). Done when you can state what now happens differently in one short paragraph.
2. **Name the one safety fact.** Most risky-looking changes are safe because of a single claim (for example: "this only drops already-dead cache entries"). Write that fact. If you cannot find one, say the change has no single clearing fact and list the top risks instead. Done when the fact (or its absence) is explicit.
3. **Look past grep.** Check library source at the pinned version, local patches, async/teardown order, wire formats, DB columns, feature flags, and callers in other languages or packages that share the bytes. Done when each serious path has a `file:line` or a search that found nothing (also an answer).
4. **Score risks.** Keep confirmed risks with likelihood and cost. List cleared checks separately. Never invent callers. Done when every kept risk cites evidence.
5. **Prove the safety fact.** Prefer in order: existing test or verifier case; a small script that imports the same library the app ships and calls the function under worry; a throwaway probe outside the repo if the repo cannot host it. Run it. Report the evidence rung (asserted, located, reasoned, executed, observed); aim for executed or observed. Done when the command output is in the report, or the fact is marked **unproven** with why.
6. **Leave a cheap catch when useful.** If the proof should stay, add it as a test or verifier case in the repo's normal layout (seen failing once on a planted break). Skip if the user only asked for a report. Done when added or explicitly skipped.
7. **Report.** What changed; the safety fact with ladder rung and proof; risks; cleared; before-merge cheapest repro.

## Outputs

- The report from step 7.
- Optional lasting test/verifier case if step 6 ran.

## Stop conditions

- No runnable environment for the fact: mark unproven, give the exact command the human must run, and stop.
- Change is too wide for one fact: say so; optionally suggest `arena` for competing reviews; do not fake a single fact.

## Failure handling

- Proof fails: the change is not safe as claimed. Report the failure; do not soften the fact.
- Proof passes but a confirmed risk remains: keep the risk; the fact was not sufficient.

## Must not

- Hand back a confident writeup with no run.
- Treat "it compiles" or caller grep as proof of safety.
- Commit unless the user asked to land a lasting check.
