---
name: make-verifier
description: Build a project's own verifier, one command that runs the real app the way a user does and checks each feature's actual output, and prove each check can fail. Use when asked to make a verifier or verification harness for a repo, or when a project has no scripted way to show its UI, CLI, service, or library works.
disable-model-invocation: true
---

# Make verifier

Leave the repository with one command that runs the real artifact, exercises each user-visible feature, asserts on what it actually produces, and exits non-zero when any feature is broken.

## When to use

- The user asks for a verifier, a verification harness, or a way for agents to prove the app works.
- A repo's only checks are unit tests that never run the built artifact.

Not for:

- Checking one change once: run it directly.
- Unit test coverage of internal functions: that is ordinary test work.

## Inputs

- A repository that can be built and run on this machine.
- Credentials or services the app needs to start. When missing, see Failure handling.

## Procedure

1. **Find how it runs.** Read the build and run entry points: package manifest scripts, `Makefile`, CI workflow, Dockerfile, README. Done when you have started the artifact once, or called it once for a library, and seen it respond.
2. **List the features (shared vocabulary).** Collect user-visible behaviors from where they are declared: routes, CLI commands and flags, exported API, pages. Name each the way a user would, with how to reach it — this list is the map agents use instead of guessing ("the thingy in the left sidebar"). Done when each item names the declaration it came from (`file:line`).
3. **Isolate the run.** Start the artifact against a temporary directory, a free port, and seeded data the verifier creates and removes. Done when two runs in a row both start from the same clean state.
4. **Write one check per feature.** Drive the artifact as a user would: invoke the CLI with real arguments, send real requests, load the page in a headless browser, run an example program against the library. Assert on content (output text, response body, rendered DOM, file written). Write expected values out in the check; do not import them from the code under test, or the check will agree with the bug. Done when every check passes at `HEAD`.
5. **Prove each check can fail.** In a scratch worktree, break the behavior each check covers (change one line or one input) and run that check. Break the effect, not the trigger: keep the button, toast, or response, and make the state change behind it not happen (or happen to the wrong target). Done when every check has been seen failing once; then delete the worktree.
6. **One entry point.** Wire the checks behind the repo's usual command style, for example a `verify` script in the package manifest or a `make verify` target. It prints one line per feature with pass or fail and exits non-zero on any failure. If a full run exceeds two minutes, add a fast subset and name both.
7. **Point agents at it.** Add one line to the repo's `AGENTS.md` (create it if absent) naming the command and saying to run it before claiming behavior works. Done when the line names the exact command.
8. **Report.** Run the entry point at `HEAD` and include its output.

## Outputs

- The verifier files, placed where the repo keeps scripts or tests.
- The entry-point command and its `AGENTS.md` line.
- A report: features found (with sources), checks written, the failure each check was seen to catch, features left uncovered and why, and the final run's output.

## Stop conditions

- The artifact cannot start without something only the user has (secrets, a paid service, hardware): stop after step 1 and name what is needed.
- More than about thirty features: cover the ones the user names or the most used first, report the rest as uncovered, and stop.

## Failure handling

- A check passes when its behavior is broken: the check is wrong. Fix the assertion before moving on; never keep a check that was not seen failing.
- A check fails at `HEAD`: you found a bug or a wrong expectation. Report it with the output; do not change product code to make it pass.
- The app needs a change to be drivable (no way to set a port, no seed hook): report the smallest change and ask before making it.

## Must not

- Mock or stub the artifact under test.
- Assert only on exit codes or "did not crash".
- Change product code to make a check pass.
- Leave processes, ports, or temporary data behind.
- Commit.
