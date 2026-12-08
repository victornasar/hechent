# Philosophy

**Ethos:** ship extremely fast at high quality. Agents already write code quickly; quality holds when the repo makes the right thing the default — types, boundaries, checks, proof you can re-run — not when a human reads every line or steers every step. **Verification is the main agent spend:** proving behavior beats generating more code. An agent claiming it works is not evidence; it must demonstrate that it works. Comments and other unenforceable prose are not part of that control: they go stale and give agents an escape hatch to justify a patch. Judgment (rules, skills, prompts) is the thin residual, eval'd and expired when the model or the environment absorbs it.

Build levers, not rulebooks. A lever is code the agent leaves behind that checks or does the work: a verifier that drives the real app, a lint, a property test. It gets more valuable as models improve. A rulebook is prose the agent rereads on every task, and it gets less valuable as models improve ([ADR 0005](docs/adr/0005-levers-over-rulebooks.md)). Spend tokens where they buy something — for runtime work, that is mostly verification. The more deterministic, the better.

Agents make engineering discipline more important, not less. They produce code faster than a human can check it, so whatever is not checked by a tool is checked by nobody, or by an expensive human at the end. The existing codebase is their primary input: every bad pattern, workaround, deprecated API, or piece of debt looks "established" and is more likely to be copied. At high volume that multiplies. Keep foundations clean — delete or constrain what you do not want reproduced — so new changes stay healthy.

This file is the single source for Hechent's principles. Skills cite principles by name; they do not restate them.

## Where facts come from

Invest from the base up. Wider, more deterministic layers first; prose last.

1. **Codebase and static constraints.** Shape, APIs, types, lints, architecture boundaries, and what the history already says — so illegal states are hard to express and agents copy the right pattern by default. Directory layout is context: put boundaries in the tree and enforce them with import or dependency rules so agents cannot wire the wrong layer to the wrong place. Remove dead and legacy surfaces you do not want copied.
2. **Runtime and formal verification.** Tests, verifiers that drive the real app (shared feature vocabulary + a reusable driver/CLI), invariants, property checks, and formal tools where they pay — proof of behavior, not explanation of intent. Formal methods are another layer in the environment, not a silver bullet.
3. **Prose.** Rules, skills, prompts, agent reasoning — only for decisions the layers above cannot settle, and only while evals show they help.
4. **Human review.** Judgment on what still cannot be automated. As the base hardens, review shrinks toward inspecting verification artifacts (proof commands, screenshots, recordings, diagrams, formal results) — not line-by-line code reading. Spend it there, not on catching what a type checker would have caught.

This is an allocation of effort, not a ranking of importance. Human review matters most, which is why the base must catch almost everything first.

## The evidence ladder

Every claim an agent makes sits somewhere on this ladder. Report where it stopped.

1. **Asserted.** The agent said so. Worth nothing on its own.
2. **Located.** It points at a real `file:line`, doc, or library source.
3. **Reasoned.** It walked the failure case step by step and showed it cannot happen.
4. **Executed.** A check, test, or script ran against the real code and its output is shown.
5. **Observed.** The behavior was reproduced in the running system.

"It compiles" is rung 4 for "it compiles", and rung 1 for "it works". (Adapted from pstack's `blast-radius`.)

## Principles

Each principle has two failure modes. "Not" names the one on the other side, so a principle cannot be used to justify its opposite excess.

### Deterministic first

If a tool can establish a fact reliably, run the tool instead of reasoning about it.

- In practice: search before guessing where something is used; typecheck before claiming types line up; run the test before claiming behavior.
- Not: building bespoke tooling for a one-off question a single read would answer.

### Understand before implementing

Investment in understanding scales with uncertainty and risk.

- In practice: read the code that will change and the code that calls it before editing; confirm domain terms against the glossary.
- Not: planning documents for a typo fix.

### Process proportional to risk

The workflow adapts to the change. Two dials are set independently:

- **Planning depth** is driven by uncertainty: how clear is the intent and the route?
- **Verification depth** is driven by consequence: what breaks, for whom, and how hard is it to undo?

A one-line permissions change can be clear (little planning) and consequential (strict verification, human sign-off). Diff size predicts neither.

- Not: one fixed pipeline for every task, in either direction.

### Root cause over bandaids

Fix the first place the system went wrong, not the place the symptom surfaced.

- In practice: reproduce first; ask whether the triggering state is legitimate. If it is, handle it where the code broke. If it should never exist, a guard there hides the bug, so find what produced it. Guards, retries, swallowed errors, and clamped values are the usual disguises. Fix every instance of the pattern, not just the one reported.
- When two fixes fail on the same assumption, stop and test the assumption directly.
- Not: a rewrite where a proportionate fix exists. Agents changed the economics of the right fix, not the economics of every fix.

### Evidence before explanation

No claim of working behavior without evidence from execution. Compiling or unit tests alone do not prove the product works. A check that did not run is reported as not run. A failing check is reported as failing. Prefer reusable verification tooling (one command agents re-run) over reinventing how to drive the app each session. Present artifacts a human can inspect: command output, screenshots, recordings, diagrams, formal results.

- In practice: every "verified" in a report names the command, its result, and the revision it ran against; for UI/CLI flows, run the real artifact before claiming done.
- Not: manufacturing evidence where none is meaningful (a screen recording of a README edit), or treating "I inspected the code" as verification.
- Token budget: when the change has runtime behavior, spend most of the session on verification and fixing what it finds — aspirational majority, not a rigid quota.

### Domain language matters

Shared, precise vocabulary lets an agent navigate an unfamiliar codebase and lets a human read the agent's output without translation.

- In practice: one canonical term per concept, recorded in the glossary when resolved; ADRs only for decisions that are hard to reverse, surprising without context, and the result of a real trade-off.
- Not: documentation written for its own sake.

### Human attention is expensive

Interrupt the human for decisions, never for facts the agent could look up.

- In practice: batch questions; give a recommended answer with each; proceed on reversible work and present the result; when a reversible decision is the human's, build the alternatives and let them pick by example; pause for irreversible or outward-facing actions (merge, deploy, data deletion, messages to people).
- Not: autonomy over decisions that belong to the human (scope, product trade-offs, accepting risk).

### Preserve knowledge

A decision that matters must outlive the conversation that made it.

- In practice: resolved terms go to the glossary, hard decisions to ADRs, the destination to a spec, the evidence to the PR, recurring lessons to checks or instructions.
- Not: a transcript archive nobody reads.

### Minimal orchestration

Use the fewest agents and tools that reach the result. A subagent earns its place by one of three things: a fresh context that removes bias (review), protection of the main context from bulk (wide reading), or genuinely independent work.

- Not: parallel agents as decoration, or a single overloaded context that has stopped reasoning well.

### Build the lever

For non-trivial work, build the tool that does it or proves it (a script, codemod, check, or verifier) instead of working by hand. The tool is what a reviewer re-runs.

- In practice: a claim that a feature works comes with the command that shows it; a sweep of similar edits comes with the script that made them.
- Not: a framework where a twenty-line script would do.

### Skills expire

Every skill is a hypothesis about a gap in the current model. It ships with an eval and a cut rule written before the first run, is re-run when the model changes, and is deleted when it stops beating the no-skill arm.

- Not: keeping a skill because it once helped.

### Encode lessons in structure

Every material agent mistake becomes a system improvement, not only a bugfix. Prefer, in one pass: fix the root cause; add a deterministic check that would have failed; change the API or architecture so that class of error is hard or impossible; search for the same pattern elsewhere. Preference order for the lasting control: type constraint or lint rule, test, CI check, repository instruction, skill change. Skip encoding only for true one-offs, with a reason.

Nuance tends to become slop under agent volume. If correct use of an API needs careful judgment humans barely hold, do not leave it in product code with a warning — redesign the API or ban it with a check so the misuse cannot ship. Prose that explains the nuance will be ignored next run.

**Ban justifying code comments.** Markdown, comments, rules, and skills are easy places to justify not doing the hard fix. Comments go stale; humans rarely read them; agents treat them as permission to patch around the clash (timers, retries, "do not remove" excuses). A small human correction also gets over-rotated into an unbreakable rule. Do not ship comments that explain a workaround, warn the next agent, or restate the code. Delete them. If the constraint is real, encode it as a lint or type error whose message names the root cause and the allowed path. Comments are not enforceable, so they are not the control. Keep only what a tool or license requires (for example a license header or a generated-file marker).

- In practice: a mechanical rule (banned API, banned timer/patch pattern, import boundary between folders, file location) becomes a check whose failure text tells the agent what to fix. Only true judgment calls become prose in skills or AGENTS.md — and those expire under cut rules.
- Not: a comment, skill, or AGENTS.md line that forbids a symptom while the wrong architecture stays reachable.

### Review the engineering system itself

Each meaningful task is evidence about the environment agents work in. Look at what went wrong and change the environment so the next run starts better. Done enough times, there is less code to babysit: agents can open and merge most of their own changes because checks and shape already enforce quality, and humans mostly review the proof.

- In practice: after a correction, leave a check or a design change before closing the loop (`correct`, `reflect`, `bugs-to-tests`, `prose-to-checks`, and the tier-1 levers).
- Not: retrospectives that produce feelings instead of diffs, or fixing the instance and hoping the class never returns.
