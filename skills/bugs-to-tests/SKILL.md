---
name: bugs-to-tests
description: Mine a repository's history for bugs that were fixed and turn each into a regression test proven to fail when the fix is reverted, using a property test when the bug belongs to a class. Use when asked to turn past bugs or fixes into tests, or to harden a codebase against regressions.
disable-model-invocation: true
---

# Bugs to tests

Make every bug the repository has already fixed impossible to reintroduce silently, by leaving a test for each that fails without its fix.

## When to use

- The user asks to turn fixed bugs into tests, or to protect past fixes from regressing.
- A class of past bugs should become a property test over generated inputs (not only one example).

Not for:

- A bug that is still open: fix it with `run-ticket`.
- General coverage work unrelated to known bugs.
- Model checking or proofs beyond generated inputs: use `make-formal-verifier`.

## Inputs

- A repository with history. Optionally a range (`--since`, a tag) or a list of commits or issues; default is the whole history.
- A working test runner. If there is none, see Failure handling.

## Procedure

1. **Find the fixes.** Search history for fix commits: `git log --oneline -i --grep='fix\|bug\|regress\|crash\|broken\|revert'`, plus reverted commits and commits that close issues. Done when you have a list of candidate commits.
2. **Keep the real ones.** For each candidate, read its diff. Keep it if it changes source behavior; drop typo, docs, formatting, and dependency-only commits. Write one sentence per kept fix: the input or state, the wrong behavior before, the right behavior after. Done when every kept fix has its sentence.
3. **Check for an existing guard.** Search the tests for one that covers the sentence. Run it with the fix reverted (step 5's method). Done when each fix is marked guarded (an existing test fails without it) or unguarded.
4. **Write a test for each unguarded fix.** Put it beside the tests for the code the fix touched, named after the behavior, not the commit. When the bug belongs to a class (any input of a shape, any seed, any order), write a property test over generated inputs instead of one example. Done when each test passes at `HEAD`.
5. **Prove each test guards its fix.** In a scratch worktree at `HEAD`, reverse-apply only the fix's source hunks (`git show <fix> -- <source paths> | git apply -R`), then run the new test. Done when it fails; if the revert no longer applies cleanly, reintroduce the old behavior by hand and say so.
6. **Run the whole suite.** Done when it passes, or fails exactly as it did before you started.

## Outputs

- The new tests in the repository's test locations.
- A table: fix commit, behavior sentence, test name, guarded before (yes or no), failing-without-fix evidence (command and result).
- Fixes skipped, each with the reason.

## Stop conditions

- More than about twenty unguarded fixes: do the most recent or most severe first, report the rest as a list, and stop.

## Failure handling

- No test runner: report that, and propose adding the project's standard one as a separate change before continuing.
- A test cannot be made to fail without its fix: the test is wrong or the fix was not the cause. Rewrite or drop it; never keep a test that was not seen failing.
- The old behavior can only be shown through the UI: write the check in the repo's verifier if it has one, or suggest `make-verifier`.

## Must not

- Change source code. This skill only adds tests.
- Keep a test that was not seen failing without its fix.
- Commit.
