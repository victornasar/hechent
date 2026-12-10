# prototype eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

The skill exists to take the user out of design back-and-forth ([pstack review](../../docs/research/references.md#third-review-2026-12-10-ui-without-the-human-as-bottleneck)). A use is judged on the user's attention, not on how good the design looks.

## What a use must produce

- A sheet with two to four variants built from real repository material, each screenshotted at 390 and 1440 wide and described by the agent per criterion.
- A choice the user makes in one reply after seeing the sheet, with no further design rounds on that question before the build request.
- During the build that follows, the decided question is not reopened.

Record for each use: the user's messages from request to choice, wall time, cost where known, and whether the built screen needed further nudges on the decided question.

## Cut rule

Keep `prototype` only if at least two of its first three real uses produce what is described above, each with its evidence recorded in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Changes before first use

**2026-12-10, step 3: the current version is variant 1 when the thing exists.** Observed: the first request the user wrote for this skill ("the mobile nav sheet. I don't like the current one… Include the current one as a variant") had to ask for the control by hand. Without it the user compares new options with each other and not with what ships, and "keep the current one" is not on the sheet. The cut rule is unchanged.

## Use log

None yet.
