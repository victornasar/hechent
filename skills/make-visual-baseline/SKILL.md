---
name: make-visual-baseline
description: "Leave a visual regression check: screenshots of the repo's key views at fixed widths and states, diffed against accepted baselines, failing on any unexplained pixel change, with a review sheet of baseline, actual, and diff. Use when screens break without anyone noticing, when the user re-checks unchanged screens after every change, or when a UI migration must keep the look identical."
disable-model-invocation: true
---

# Make visual baseline

Leave the repository with one command that screenshots its key views, compares each against an accepted baseline, exits non-zero on any unexplained difference, and writes a sheet a person can review in a minute. Screens that should not have changed are then proven unchanged, so nobody re-checks them by eye.

## When to use

- The user re-checks screens a change should not have touched, or visual regressions reach them.
- A UI migration or refactor must keep the look identical.
- The repo's verifier checks behavior, and nothing checks how the screens look.

Not for:

- Judging whether a new design is good: that is the user's call; `prototype` or `arena` help them make it.
- Behavior (does the save persist): use `make-verifier`.
- Comparing two screenshots once: diff them directly.

## Inputs

- A repo whose UI runs on this machine. If `make-verifier` has run, reuse its feature map and isolated start.
- The views that matter. When the user names none, take them from the feature map, routes, or component stories, and list them in the report.

## Procedure

1. **Use the repo's tool first.** Look for an existing visual-test setup: Playwright Test (`toHaveScreenshot`), Storybook with a screenshot runner, Cypress image snapshots, Loki. Extend it if present; otherwise add Playwright Test as a dev dependency and use `toHaveScreenshot`. Done when you can name the tool and the command that runs it.
2. **List the views as data.** One entry per view: id (the feature map id when there is one), route or story, the steps that reach its state (open the menu, submit the form empty, hover the row), widths (default 390 and 1440), and the regions to mask. Keep the list beside the check as data the test loads. Start with the 5–15 views users see most, and the states of those views that matter. Done when every entry is complete and loads.
3. **Make rendering deterministic.** Seed the data the check needs; freeze the clock; wait for `document.fonts.ready` and network idle; turn off animations, transitions, and the text caret; set reduced motion and a fixed device scale factor; mask only regions that truly vary (timestamps, remote avatars) and name each mask in the view data. Use the browser version the lockfile pins. Done when three consecutive runs at `HEAD` show zero differing pixels on every view.
4. **Accept the first baselines.** Generate them at `HEAD` and open every image at full size. A baseline that shows a defect (fallback font, overflow, clipped text, empty image frame) is a finding: report it instead of accepting it. Done when every view has a baseline you have looked at.
5. **Set the bar.** Any differing pixel fails, with the tool's default per-pixel colour threshold. Loosen a view only for noise step 3 could not remove, and record its tolerance and cause in the view data. Done when every tolerance above zero names its cause.
6. **Prove it fails.** In a scratch worktree, make three small breaks a user would notice: a 4px change to a shared spacing token, a font that falls back, and a label pushed to wrap at 390. Run the check after each. Done when each break fails on the views it touches and passes on the views it does not; then delete the worktree.
7. **Write the review sheet.** The check writes an HTML page to a named evidence directory: for each failing or re-accepted view, baseline, actual, and diff side by side with view id, width, and state; passing views listed by id. Use the tool's own report when it already shows this. Done when a run with one planted break produces a sheet a person can judge without opening the app.
8. **Two commands.** Wire the check in the repo's usual style (a `verify:visual` script or `make visual`). Accepting a change is a separate command that takes the view ids to re-accept and adds their before and after to the sheet. Done when both commands are named, and the update run without ids re-accepts nothing.
9. **Point agents at it.** Add one line to `AGENTS.md`: the check command, the update command, the sheet path, and that a view is re-accepted only when the task asked for that visual change, with the sheet linked in the report. Done when the line names the exact commands and path.
10. **Report.** Run the check at `HEAD` and include its output, the view list, the three breaks and what caught each, any tolerances, and the defects found in step 4.

## Outputs

- The view list (data), the visual check, the baselines, the check and update commands, the sheet location, and the `AGENTS.md` line.
- The report from step 10.

## Stop conditions

- Rendering stays unstable after removing the noise sources in step 3 (GPU-dependent drawing, remote content that cannot be seeded): ship the stable views, report the unstable ones with the differences measured, and stop.
- The app cannot start without something only the user has: stop after step 1 and name it.

## Failure handling

- Baselines differ between machines because of the OS or fonts: generate and run them in one environment (CI's image or a container), and name it in the `AGENTS.md` line.
- A planted break passes: the view does not cover that element, or a mask hides it. Fix the view list or the mask before going on.
- The check fails at `HEAD` right after acceptance: report it with the sheet as instability or a real change; do not re-accept.

## Must not

- Re-accept a baseline to make a failing diff pass when the change was not asked for.
- Mask or loosen a region to hide a difference you have not explained.
- Accept a baseline you have not looked at.
- Change product code to make the check pass.
- Commit.
