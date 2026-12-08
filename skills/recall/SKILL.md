---
name: recall
description: Rebuild where the user left off from the repository's live state (branches, worktrees, uncommitted changes, stashes, recent commits, open pull requests) and any session history the harness keeps, and hand back a short brief of what is in flight and the next step for each. Use when the user asks to catch up, what they were working on, or where they left off.
disable-model-invocation: true
---

# Recall

Give the user an accurate, short picture of their unfinished work, built from evidence they can check rather than from memory.

## When to use

- The user asks to catch up, what they were working on, where they left off, or what is unfinished.

Not for:

- What changed in this chat since their last message, or waits in-thread: use `catch-up`.
- Planning new work: use `restate`.
- Status reports for other people: this brief is for the user.

## Inputs

- The repository (or a parent folder holding several). Optionally a topic or time window; default is the last two weeks.

## Procedure

1. **Read the live state.** Run, for each repository in scope: `git status --short`, `git stash list`, `git worktree list`, `git branch --sort=-committerdate --format='%(committerdate:relative) %(refname:short)' | head -15`, and `git log --all --since='2 weeks ago' --author="$(git config user.email)" --format='%h %ad %s' --date=short`. Done when each command's output is recorded.
2. **Read open pull requests and issues,** if the repository has a hosted remote and its CLI is authenticated: the user's open pull requests with their check and review status. Done when recorded, or when you have noted the CLI is unavailable.
3. **Read session history,** if the harness keeps it locally and the user's request covers it: the most recent sessions for this repository, reading only their last messages for what was left unfinished. Done when recorded, or noted unavailable.
4. **Group into threads of work.** One thread per branch, worktree, or pull request, with related commits, stashes, and sessions attached. Done when every item from steps 1 to 3 belongs to a thread or is listed as loose.
5. **Judge each thread's state** from evidence: merged, ready (pushed, checks green), blocked (failing checks or requested changes, quoting the failure), in progress (uncommitted or unpushed work), or abandoned (no activity in the window and superseded). Done when each thread has a state and the evidence behind it.
6. **Name the next step** for each unfinished thread: one concrete action. Done when each has one.

## Outputs

A brief, most recent first:

- **Thread:** name, repository, branch or pull request.
- **State,** with its evidence (a command result, a check name, a date).
- **Next step.**

Then loose items (stashes, dirty files not tied to a thread). Keep it to one screen; offer detail on request.

## Stop conditions

- Nothing in flight: say so in one line.

## Failure handling

- Session history unavailable: build the brief from git and the remote alone, and say which sources were used.

## Must not

- Change anything: no checkout, stash pop, commit, push, or pull request edit.
- Report a state without its evidence.
- Guess at work that left no trace.
