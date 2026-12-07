# recall eval

Field eval for a user-invoked skill ([docs/skill-authoring.md](../../docs/skill-authoring.md#eval-and-cut-rule)). Written before the first use.

## What a use must produce

A brief whose every state is backed by quoted evidence, which the user confirms matches where they actually left off.

Record any thread the user says was missed or misjudged.

## Cut rule

Keep `recall` only if at least two of its first three real uses produce what is described above, each with its evidence recorded in the use log. Delete it if fewer do, or if it goes unused for 90 days after its first use. Re-run the three-use check when the model changes.

## Use log

**2026-12-06, hechent, somali-civ, docket.** Brief built from `git status`, stashes, worktrees, branches by date, the user's commits in two weeks, and open pull requests (none). Not yet confirmed by the user; counts toward the cut rule only once they confirm it matches.
