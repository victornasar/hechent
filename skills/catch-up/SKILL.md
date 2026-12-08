---
name: catch-up
description: "Catch the user up on what changed in this chat since their last message, in plain words, and list every call still waiting on them with a recommended pick and enough evidence to decide from the reply alone. Use when they ask to catch up on this chat, what happened while they were away, or what is waiting on them here."
disable-model-invocation: true
---

# Catch up

Bring the user current on this conversation after they stepped away. Separate what happened from what only they can decide. Do not dig into git history for unfinished branches — that is `recall`.

## When to use

- The user asks to catch up on this chat, what happened since they last wrote, or what is waiting on them in this session.
- A long multi-agent turn finished and they need the waiting calls, not the work log.

Not for:

- Where they left off across branches, worktrees, and PRs: use `recall`.
- Sharpening new intent: use `restate`.
- Status for other people or a written report outside this chat: say so and stop; this brief is for the user in-thread.

## Inputs

- This chat: the user's last message before the catch-up ask, and everything after it (agent turns, subagent reports, tool results already in context).
- Live status only for items this chat already touched (open PR checks, a running job), if a CLI is available. Do not invent items.

## Procedure

1. **Anchor.** Find the user's last message before this catch-up request. Everything after that is in scope. Notifications and subagent chatter are not their messages. Done when the anchor is named (quote or paraphrase one line).
2. **Collect changes and waits.** List what actually changed for the user after the anchor, and every action item still waiting on them (product choice, approval, irreversible step, access only they have) — including waits raised before the anchor if still open. Work the agent can still do is not a wait. Done when each wait has a link or name and a fact status, or is marked unknown.
3. **Check facts you will show.** For each PR, check, or claim you will cite, confirm current state. Correct stale numbers out loud. Done when each cited fact is checked or marked unchecked.
4. **Write the brief** in this order:
   - One opening sentence: what waits on them, or that nothing does.
   - What happened: under ~100 words of narrative (shorter if little happened). Prefer embedded screenshots or diagrams already produced over prose. Then at most one short bullet per user-asked outcome: result and state (done / running / failed / not checked). Plain speech ("search was slow from a missing index"), not CI jargon.
   - At most three extra lines that change what they know or must do.
   - Action items: for each, the call they own, your recommended pick, what it changes for users, evidence for the pick, and risk. Shared calls state the pick once, then item bullets. Options list every option with gain and cost.
   Done when they could decide each wait from this reply alone.
5. **Stop.** Read-only: no code edits, no new jobs, no posts.

## Outputs

- The brief from step 4.

## Stop conditions

- Nothing happened and nothing waits: say so in one or two sentences and stop.
- Anchor cannot be found (empty history): say what you can see and ask which message to treat as the last one.

## Failure handling

- A wait needs a fact you do not have: write `unknown` and still ask the call; do not invent the fact.
- CLI unavailable for a PR this chat opened: report last known state from the chat and mark it unchecked.

## Must not

- Invent action items to fill the reply.
- Mark something done that still waits on the user.
- Dump hashes, file paths, command logs, or test counts unless they need one number to act.
- Start new product work from this turn.
- Commit.
