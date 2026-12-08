---
name: statechart
description: "Turn a formal check (TLA+ model, Lean proof, or similar) into operator-facing Mermaid charts and plain-English bug paths for human review. Use for statechart, draw a formal model, or when reviewing formal verification next to screenshots and recordings."
disable-model-invocation: true
---

# Statechart

Run the repo's formal check and present it as review artifacts: Mermaid charts in the operator's words, plus shortest bug paths or proof gaps in plain English — so humans inspect diagrams, not TLC/Lean noise. Pair with `make-formal-verifier` (builds the check) and runtime proof from `make-verifier`.

## When to use

- The user asks for a statechart, to draw a formal model or proof, or to review formal verification results.
- After `make-formal-verifier` left a check, when handing findings to a human.

Not for:

- Building the formal check itself: use `make-formal-verifier`.
- Re-syncing a drifted formal check: use `maintain-formal-verifier`.
- Property tests for a bug class: use `bugs-to-tests`.
- UI journeys without a formal model: use `make-verifier`.

## Inputs

- A repository with a formal artifact and entry command (from `AGENTS.md` or the user): TLA+ spec + config, Lean theorem file, or another model/proof the repo already runs.
- Optional focus: which invariant, theorem, or flow to chart.

## Procedure

1. **Find the check.** Read `AGENTS.md` and the formal assets for the one-command formal run and what it covers. Done when you have the exact command and the files it reads.
2. **Run it.** Execute the command; capture exit code and raw output. Done when the run finished (pass or fail).
3. **Translate to operator language.** From the model/proof and the tool output, name states and steps as a user or operator sees them (screens, phases, outcomes) — not variable dumps or tool action names. Done when each chart state and arrow has a plain label.
4. **Draw Mermaid.** Write into a new empty output directory outside the product tree (or under `.hechent/work/<slug>/` if that convention exists):
   - **Model check (e.g. TLA+):** a state diagram (`stateDiagram-v2` or flowchart) of reachable operator states and transitions; mark states that break an invariant; for each break, the shortest path as a numbered list in plain words.
   - **Proof (e.g. Lean):** a lemma dependency chart and, when useful, a proof-tree chart; mark unproven gaps (`sorry`), failing steps, and custom axioms.
   Keep charts small enough to read (prefer coarsening labels over hiding bug-path states). Done when the Mermaid files and a short `report.md` exist.
5. **Replay bug paths when the model claims to describe code.** For each shortest break path, try the same sequence against the real product (test or live repro), one step per action. If the product does not break, treat the model as wrong until proven otherwise. Done when each path is labelled reproduced, not reproduced, or not applicable (proof-only).
6. **Show and hand off.** Paste the Mermaid into the reply as fenced `mermaid` blocks; give the regenerate command (step 1) and the output directory. Optionally add one `AGENTS.md` line: formal command + "present with `statechart` before claiming the property to a human."

## Outputs

- Output directory with Mermaid chart file(s), `report.md` (verdict, bounds, bug paths or proof gaps, what the model leaves out).
- The charts and paths in the reply for human review.
- Replay results when step 5 applied.

## Stop conditions

- No formal artifact or run command: stop and suggest `make-formal-verifier`.
- Tool missing (TLC, Java, Lean, …): name the install; do not invent a chart from unread output.
- Model too large to draw whole: chart only bug paths (or say pass with state count); do not fake a full graph.

## Failure handling

- Formal command fails for environment reasons: report the log; no chart.
- Chart would hide a breaking state to look clean: keep the break marked; coarsen other labels instead.
- Replay disagrees with the model: report both; do not weaken the invariant to match the code unless the user asks.

## Must not

- Copy another pack's statechart scripts, pins, or renderer paths into the repo.
- Claim a chart pass means the whole product is verified.
- Change product or formal sources to make the chart prettier.
- Commit chart output into the product tree unless the user asks.
- Commit.
