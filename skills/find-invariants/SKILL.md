---
name: find-invariants
description: Find the rules a codebase silently relies on (totals that must balance, values that must stay in range, states that must not follow each other, results that must not depend on order or repetition), then prove each with a property test over generated inputs or produce a counterexample. Use when asked to find invariants, prove properties, fuzz, or harden core logic.
disable-model-invocation: true
---

# Find invariants

Turn the assumptions the code depends on into executable properties, and either prove them across many generated inputs or find the input that breaks them.

## When to use

- The user asks to find invariants, prove properties, fuzz, or harden core logic (accounting, simulation, parsing, state machines, permissions).

Not for:

- Example-based tests for known bugs: use `bugs-to-tests`.
- UI behavior: use `make-verifier`.
- Model checking or proofs when property tests cannot reach the case: use `make-formal-verifier`.

## Inputs

- A repository and, optionally, the area to focus on. Default: the core logic most other code depends on (the most imported modules that hold no UI).
- The repository's test runner and, if present, a property-testing library. If none is present, write generators by hand with a seeded random source rather than adding a dependency without asking.

## Procedure

1. **Collect candidate invariants.** Read the focus area's types, assertions, comments, docs, and existing tests for claims that must always hold. Look for these shapes: conservation (what goes in equals what comes out plus what is stored), bounds (shares in 0 to 1, counts never negative), consistency between two representations of the same thing, legal transitions, determinism (same seed, same result), idempotency (applying twice equals once), and order independence. Done when each candidate is one sentence with the `file:line` that implies it.
2. **Make each executable.** Write the property as a function of generated inputs (states, seeds, sequences of actions) that returns pass or a description of the violation. Generate inputs through the code's own public entry points, so every input is a state the program can actually reach. Done when each property runs.
3. **Hunt for counterexamples.** Run each property over many inputs: at least a few hundred cases, or as many as fit in about a minute. Include long sequences and edge values. Done when each property has passed every case or produced a failing input.
4. **Shrink counterexamples.** For each failure, reduce the input to the smallest one that still fails (shorter sequence, fewer steps, simpler values). Done when removing anything more makes it pass.
5. **Classify.** A counterexample is a bug (the property is right), a wrong property (the code is right, the sentence was too strong: rewrite it and rerun), or undecided (needs the user). Done when each is labelled with its reasoning.
6. **Keep the proven properties.** Add each passing property to the test suite with a fixed seed and a case count that keeps the suite fast; mark heavy ones the way the repo marks slow tests. Done when the suite passes.

## Outputs

- Property tests in the repository's test locations.
- A report: each invariant (sentence and source), its status (proven over N cases, bug with its shrunk counterexample, rewritten, undecided), and for bugs the reproduction command.

## Stop conditions

- A counterexample suggests data loss, money, or security impact: report it at once, before continuing the hunt.

## Failure handling

- Inputs cannot be generated through public entry points without huge effort: write the property against a smaller unit and say so.
- A property is too slow to keep in the suite: keep a small fixed case count in the suite and record the large-run command in the report.

## Must not

- Change source code to make a property pass. Bugs are reported; fixing is a separate change.
- Weaken a property after it finds a bug, unless step 5 shows the property was wrong.
- Add a dependency without the user's approval.
- Commit.
