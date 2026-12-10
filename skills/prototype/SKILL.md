---
name: prototype
description: "Settle one UI or interaction choice cheaply: throwaway variants in a scratch folder behind one switcher, built from the repo's real content and tokens, screenshotted at phone and desktop, on one sheet with a recommendation. Use when the user wants to see layout, density, or interaction options before building, or a design choice would otherwise take rounds of nudges."
disable-model-invocation: true
---

# Prototype

Turn one open design question into one decision the user makes by looking: a few throwaway variants built from the same real content, screenshots on one sheet, and a recommendation. The prototype is an instrument for the decision; the real build happens afterwards through `run-ticket`.

## When to use

- The user wants to see options for a layout, density, flow, or interaction before it is built.
- A UI choice would otherwise be settled by rounds of "smaller… no, back… try it on the left".
- A behavior or timing question an experiment can settle (transition duration, debounce, ordering): observe it instead of debating it.

Not for:

- Comparing working implementations in the real codebase against the same checks: use `arena`.
- A choice the repository or its `DIRECTION.md` already settles: follow it and build.
- Shipping code: the prototype is never merged. Build the chosen variant with `run-ticket`.

## Inputs

- The question, as one decision ("how dense is the run list", "drawer or page for settings"). If the request holds several, take the one that blocks the others and list the rest in the report.
- Real material from the repo: copy, a data fixture or realistic records, design tokens or the stylesheet, `DIRECTION.md` if present. When one is missing, use the closest real source and name the gap on the sheet.
- A way to render and screenshot: the repo's verifier, a browser tool, Playwright, or headless Chrome.

## Procedure

1. **Scope the decision.** Write the question in one line and the one to three criteria the user will judge by, taken from the request or `DIRECTION.md` (for example "scan 50 runs on a phone without sideways scrolling"). Done when each variant will give one answer to the question.
2. **Pull real material.** Put the tokens (colour, type, spacing) and a content sample into a scratch folder: `.hechent/work/prototype-<slug>/` when `git check-ignore -q .hechent/work` succeeds, otherwise a temporary directory outside the repo. Include the worst real case the content allows (longest name, empty list, the largest count a real user reaches). Done when every variant can render from the same material file.
3. **Name the variants.** Two to four, differing on the question itself, each in one sentence. When the thing already exists, variant 1 is the current version, rebuilt unchanged and labelled "Current", so every option is judged against what ships today and "keep it" stays a possible answer. Include the plain conventional option when it is a real contender, and one option the user did not ask for when it meets the criteria in a different way. Done when no two sentences describe the same result.
4. **Build behind one switcher.** One page in plain HTML, CSS, and JavaScript, or the lightest stack that renders the idea; variants switched by labelled buttons and number keys. No production framework, tests, or abstractions. For an interaction, make it work enough to drive (hover, open, submit, drag). Done when each variant renders from the shared material.
5. **Capture and look.** Screenshot each variant at 390 and 1440 pixels wide, plus the key interaction state where the question is about one. Record a short video only when the question is motion or timing. Open every image at full size. Done when every variant has images and a line per criterion saying what you saw.
6. **Make the sheet.** Write `index.html` in the scratch folder: one row per variant with its sentence, its images, and its line per criterion. Put the recommendation at the top with one reason tied to a criterion. Done when the sheet opens from disk without a server and fits on one or two laptop screens.
7. **Hand off.** Report the question, the recommendation, the sheet path, and the scratch path, and say the prototype is throwaway. When the user picks, write the build request for `run-ticket`: the chosen variant, its criteria as checks, and the material it used. If the user is away, proceed on the recommendation and record it as an assumption the reviewer can reverse.

## Outputs

- The scratch folder: switcher page, shared material, screenshots, and the `index.html` sheet.
- A report: question, criteria, variants, recommendation with its reason, the two paths, other decisions found but not prototyped, and the build request once a variant is chosen.

## Stop conditions

- No single decision can be named: say which decisions are tangled, ask the user to pick one, and stop.
- The variants look the same on the criteria: report that the choice does not matter, recommend the simplest, and stop.
- The answer depends on the real backend or real data volume (load time, data-dependent layout): recommend `arena` in the real codebase and stop.

## Failure handling

- No way to take screenshots: give the switcher path for the user to open, and mark every criterion line as not seen by you.
- No tokens or content in the repo: build from the closest real source (a live page, the README, an existing screen), and name what was missing on the sheet.

## Must not

- Write inside the repo's source tree, or commit.
- Use lorem ipsum, placeholder images, or invented copy when real content exists.
- Polish a variant beyond what the decision needs.
- Ask the user to choose between variants you have not looked at.
- Build the chosen variant inside this skill.
