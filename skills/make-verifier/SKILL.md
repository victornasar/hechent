---
name: make-verifier
description: "Build a project's runtime verifier: feature map as shared vocabulary, one command that drives the real app and checks each feature, each check seen failing. Use for make-verifier, create a verification skill/harness, or when a repo has no scripted way to prove UI/CLI/service behavior."
disable-model-invocation: true
---

# Make verifier

Leave the repository with a feature map agents share, and one command that runs the real artifact, exercises each mapped feature the way a user would, asserts on what it produces, and exits non-zero when any feature is broken. This is Hechent's runtime verification lever (same job as pstack's create-verification-skill; leave a command and map in the repo, not a copied skill file).

## When to use

- The user asks for a verifier, verification harness, runtime verification, feature map, or "create a verification skill" for this repo.
- A repo's only checks are unit tests that never run the built artifact.

Not for:

- Checking one change once: run it directly.
- Unit test coverage of internal functions: that is ordinary test work.
- Exhaustive properties / model checking: use `make-formal-verifier` (or a property test via `bugs-to-tests` when a past bug class is enough).

## Inputs

- A repository that can be built and run on this machine.
- Credentials or services the app needs to start. When missing, see Failure handling.

## Procedure

1. **Find how it runs.** Read the build and run entry points: package manifest scripts, `Makefile`, CI workflow, Dockerfile, README. Prefer the repo's documented dev command. Note ports, env, seed, auth. Done when you have started the artifact once, or called it once for a library, and seen it respond.
2. **Write the feature map.** Collect user-visible behaviors from where they are declared: routes, CLI commands and flags, exported API, pages, menus. Put the map next to the verifier as data the checks load (for example `features.json` or a typed table in the verify module) — not a free-prose wiki. Each entry has: stable id, user-facing name, how to reach it (navigation or command), what observable end state proves it works, and `file:line` for the declaration. Start with the most used features (about 3–5 if the app is large; otherwise all you can name under about thirty). This map is the shared vocabulary so agents do not guess ("the thingy in the left sidebar"). Done when each entry is complete and loadable.
3. **Isolate the run.** Start the artifact against a temporary directory, a free port, and seeded data the verifier creates and removes. Add a **doctor** check: process up, right build, port owned by this run, auth usable. Done when two runs in a row both start from the same clean state and doctor passes.
4. **Write one check per map entry.** Drive the artifact as a user would: invoke the CLI with real arguments, send real requests, load the page (browser/CDP when the surface is web), run an example against the library. Assert on content and side effects (output, body, DOM, files, rows) — action and resulting state, not only "did not crash". Write expected values out in the check; do not import them from the code under test. Prefer stable handles (labels, routes, prompts) over coordinates. Done when every mapped feature has a check that passes at `HEAD`.
5. **Prove each check can fail.** In a scratch worktree, break the behavior each check covers and run that check. Break the effect, not the trigger: keep the button, toast, or response, and make the state change behind it not happen (or happen to the wrong target). Done when every check has been seen failing once; then delete the worktree.
6. **One entry point.** Wire doctor + checks behind the repo's usual command style, for example a `verify` script or `make verify`. It prints one line per feature with pass or fail and exits non-zero on any failure. Name where evidence (logs, screenshots if any) is written; cleanup must not delete that evidence. If a full run exceeds two minutes, add a fast subset and name both.
7. **Point agents at it.** Add one line to the repo's `AGENTS.md` (create it if absent) naming the command, the feature map path, and saying to run the command before claiming behavior works. Done when the line names the exact command and map path.
8. **Report.** Run the entry point at `HEAD` and include its output.

## Outputs

- The feature map (data next to the verifier) and verifier files where the repo keeps scripts or tests.
- The entry-point command and its `AGENTS.md` line.
- A report: map entries (with sources), checks written, the failure each check was seen to catch, features left uncovered and why, and the final run's output.

## Stop conditions

- The artifact cannot start without something only the user has (secrets, a paid service, hardware): stop after step 1 and name what is needed.
- More than about thirty features: map and cover the ones the user names or the most used first, report the rest as uncovered, and stop.

## Failure handling

- A check passes when its behavior is broken: the check is wrong. Fix the assertion before moving on; never keep a check that was not seen failing.
- A check fails at `HEAD`: you found a bug or a wrong expectation. Report it with the output; do not change product code to make it pass. Do not weaken the map journey to make it pass.
- The app needs a change to be drivable (no way to set a port, no seed hook): report the smallest change and ask before making it.

## Must not

- Mock or stub the artifact under test.
- Assert only on exit codes or "did not crash".
- Change product code to make a check pass.
- Leave processes, ports, or temporary data behind.
- Commit.
- Generate a pstack-style project-local skill file instead of a repo command and map.
