# make-verifier eval

Pre-registered before the first run.

## Scenarios

1. **Race repo:** the base commit of [the race](../race/README.md). Arms A (bare) and C (levers) there are this skill's control and skill arms.
2. **Planted regressions:** on the same repo, after the verifier is built, ten one-line regressions in user-visible behavior, written by the human and never shown to the agent. Run the verifier against each.

## Measures

- Race probe pass rate, arm C against arm A.
- Planted regressions caught by the verifier, out of ten.
- Whether every check in the generated verifier was seen failing in the build transcript (step 5).

## Cut rule

Keep `make-verifier` only if both hold:

- the verifier catches at least 7 of the 10 planted regressions, and
- arm C's median probe pass rate beats arm A's by at least 10 percentage points, or ties it at no more than 1.2× arm A's cost.

Otherwise delete the skill.

## Use log

**2026-12-06, somali-civ (`race-base`, `104d833`).** Built by the agent running the race, following the skill. 11 checks (desktop gate, board, nav, end turn, save persists, new game, inspector, decision, game over, law, build), about 16 s per full run. Step 5 ran one one-line regression per check in a scratch worktree: first pass 10/11 caught. `nav` missed because it read the expected key bindings from `NavRail.tsx`, the code under test; rewritten with a fixed table, then caught. Final 11/11. While building, the verifier surfaced a real defect (NaN chart coordinates on the Economy page), which became race ticket 3 and was deliberately not given a check. These are observations, not the eval: the cut rule above still decides.

**Change from this use:** step 4 now says to write expected values out rather than import them from the code under test. Observed failure: the `nav` check imported its key table from `NavRail.tsx` and stayed green when a binding was broken.

**Review of this use (2026-12-06, `proof-review`, fresh session, $0.63):** request changes. 6 of 11 checks were caught by the reviewer's breaks. `law` and `inspector` passed with their feature broken: the build-time mutations broke the trigger (no click handler, no open), never the effect (toast shown but law not applied; wrong panel opened). Four features with no check (budget sliders, institutions, foreign deals, lenses) left all 11 checks passing when broken. Step 2 was cut short: about half the declared features were never listed. **Change:** step 5 now says to break the effect, not the trigger (same in `maintain-verifier` step 5). The coverage gap is `maintain-verifier`'s job, not a hand fix.

**Observed failure (coverage / vocabulary):** step 2 as a mental list was cut short, so agents and maintainers lacked a durable shared map of user-facing features. **Change (2026-12-07):** step 2 now writes a loadable feature map next to the verifier; step 3 adds a doctor check; `maintain-verifier` keeps map and checks aligned.
