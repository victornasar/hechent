---
name: make-formal-verifier
description: "Leave a one-command formal check for a high-cost property tests rarely reach: model check, proof, or SMT on the real code. Use for make-formal-verifier, create a formal verification skill, model-check a race, or prove an invariant where example tests are not enough."
disable-model-invocation: true
---

# Make formal verifier

Leave the repository with one cheap, re-runnable command that checks a property in a stated scope (every ordering in a model, every input up to a bound, or a proof) for the code where a bug costs the most and ordinary tests reach the least. This is Hechent's formal lever (same job as pstack's create-formal-verification-skill; leave a command in the repo, not a copied skill file). Prefer a property test in the repo's suite (`bugs-to-tests` when the class came from a past bug) when generated inputs on real entry points are enough.

## When to use

- The user asks for formal verification, model checking, a proof, create-formal-verification-skill, or to harden concurrency, retries, state machines, parsers, or unsafe code beyond tests.
- Property tests cannot reach the case (bad event order across systems, unbounded claim, algorithm that needs a proof).

Not for:

- UI journeys and "does the page work": use `make-verifier`.
- Ordinary example regressions or property tests for a known bug class: use `bugs-to-tests`.
- An existing formal check that may have drifted after merges: use `maintain-formal-verifier`.

## Inputs

- A repository and, optionally, the area or bug to start from. Default: the strongest promise the code makes where a break harms users and tests rarely hit the failing case.
- Permission to add a tool dependency if the repo has none (ask before installing).

## Procedure

1. **Choose the target from the code.** Find a promise where a break hurts and tests miss the case. Prefer the strongest such target, not the easiest to verify. Done when the property is one plain sentence of harm and one of the claim, each with `file:line`.
2. **Let the question choose the tool.** Bad order of steps → model checker over a small model (TLA+ is the usual default for that, any language). Code behavior for every input in a bound (memory, overflow, structure invariant) → a verifier on the code or SMT. Must hold at every size → proof assistant (e.g. Lean) when needed. If no tool fits the language, say so and fall back to property tests on real entry points in the existing suite rather than a hand-wavy model of the function. Prefer what developers can install and rerun. Done when the tool and reason are named.
3. **Build the check true to the code.** Model or proof steps match indivisible steps in the code; names come from this repo; every piece points at openable code. State bounds and assumptions. Done when a reviewer can open the covered files and see the same steps.
4. **One command.** Wire a reproducible invocation (pinned tool version when possible) that the next agent will actually run on relevant changes. Record covered files/functions and the sync commit. Done when the command finishes in a time short enough to use routinely.
5. **Prove it can fail.** In a scratch change, break the property in the real code (remove a check, reorder a step). The command must catch it. Drop the scratch change. Done when the break was caught and the tree is back to the prior pass or to reported findings only.
6. **Point agents at it.** One line in `AGENTS.md`: the command, the property in plain words, and when to run it (changes touching the covered files). Done when the line is exact.
7. **Report.** Property, tool, bounds, findings in the code's words (counterexample as a short sequence of steps), how to run, what is not covered. Point the user at `statechart` to draw the model or proof for human review. Do not weaken the property to make current buggy code pass unless the user asks to change product code.

## Outputs

- Model/proof/verifier files where the repo keeps formal or test assets.
- The entry-point command and `AGENTS.md` line.
- A report: property, tool choice, bounds, mutation proof, findings, sync commit, uncovered risks.

## Stop conditions

- No strong target exists; say so and stop.
- Tool cannot be installed without the user; stop after naming what is needed.
- The only remaining targets need product redesign first; report them and stop.

## Failure handling

- Current code violates the property: report the counterexample in code terms; do not weaken the model to silence it.
- Modeling error (property wrong): rewrite the property, show why, and rerun — do not hide the finding.
- Sync doubt after later commits: tell the next agent to re-confirm before moving the sync commit forward.

## Must not

- Change product code unless the user asks.
- Copy another pack's formal or chart scripts into the repo.
- Claim a pass covers the whole system when it covers a model or bound.
- Leave a check never seen failing.
- Commit.
