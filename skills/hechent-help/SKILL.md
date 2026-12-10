---
name: hechent-help
description: "Answer questions about Hechent: setup, which skill to run, how the loop works, and what to do when a run goes wrong. Use when the user asks how Hechent works, which tool to pick, or types /hechent-help with a question."
disable-model-invocation: true
---

# Hechent help

Answer the user's question about Hechent, hand them one prompt they can send, and point at the file the answer came from. For a help question, do not start the work. They asked how; a Hechent run spends real tokens, so let them send the prompt.

A message that asks for work ("run this ticket", "fix this bug with Hechent") is not a help question. Tell them to invoke `run-ticket` (or `restate` first if the goal is fuzzy), and stop.

This skill maps questions to skills and docs that own the details. Read the file you route to before you quote it. Prefer the copy next to this skill's install (sibling folders under `skills/`), or the public tree: `https://github.com/victornasar/hechent/blob/main/` plus the path. Relative links in this folder stay here; do not invent links into sibling skill folders.

## When to use

- The user asks how Hechent works, which skill to use, how to install it, or what to do after a bad run.
- The user types `/hechent-help` with a question.

Not for:

- Doing the ticket or building a lever: invoke that skill instead.
- Changing Hechent itself: follow `AGENTS.md` in this repository.

## Inputs

- The user's question and this conversation.
- Optional: whether this project already has a verifier or formal check (look for an `AGENTS.md` lever line, or a one-command doctor/verify script). Missing levers change the answer only when the question is about proving behavior.

## Procedure

1. **Infer the need.** A named situation goes to its section below. If still unclear, ask one multiple-choice question with these options, then answer only the section they pick:
   - Get set up
   - Start a ticket
   - Pick a skill
   - Fix a run that went wrong
   - Understand the ideas
   Done when you know which section applies.
2. **Read before answering.** Open the skill or doc that owns the answer (sibling `SKILL.md`, or `README.md` / `ARCHITECTURE.md` / `PHILOSOPHY.md` from the Hechent checkout if present). Done when the answer you will give matches that file.
3. **Answer that section.** Lead with the answer. At most one example prompt in a fenced block. One public link to the source file. Keep it short unless they asked for the whole map.
4. **Stop.** Do not run `run-ticket`, `make-verifier`, or any other skill from this turn.

### Get set up

- Claude Code: link each `skills/*/` into `~/.claude/skills/`, then start a new session.
- Grok Build: run `./adapters/grok-build/install.sh` from a Hechent checkout. Linking into `~/.cursor/skills/` alone is not enough. Fully quit and reopen Grok Build, then use a new chat.
- Details live in the repo `README.md` and `adapters/grok-build/`.

If they have no app verifier and the question is about proving a change works, mention `make-verifier` once. If the question is a race or other case tests miss, mention `make-formal-verifier`. If agents keep repeating the same mistakes, mention `correct` (or `reflect` for one session).

### Start a ticket

Default path: `restate` when the goal is fuzzy, then `run-ticket` with a goal and a check that can pass or fail. `run-ticket` owns proof-first, root-cause fix, gates, and its own `proof-review` loop. The human accepts or rejects on the proof.

### Pick a skill

Read [map.md](map.md) and recommend one skill. Default for real product work is `run-ticket`. Name a lever skill when they want checks left in the repo; name an intent skill when they want clarity before building.

### Fix a run that went wrong

| Symptom | Fix |
|---|---|
| Slash skills missing after install | Grok Build: re-run `install.sh`, fully quit and reopen, new chat. Claude Code: confirm the symlink under `~/.claude/skills/` |
| Agent claimed success from a green build | Ask for the real command, flow, or stored value. Prefer a verifier from `make-verifier` |
| Verifier or feature map stale after app changes | `maintain-verifier` |
| User keeps re-checking screens a change should not have touched | `make-visual-baseline` |
| UI choice going round in nudges | `prototype` |
| Formal check drifted after the code it covers changed | `maintain-formal-verifier`; present open bugs with `statechart` if useful |
| What else could this small/risky diff break | `blast-radius` |
| Catch up on this chat / what waits on me here | `catch-up` |
| Where did I leave off across branches and PRs | `recall` |
| Leave an audit trail for a long unattended run | `show-work` |
| Overnight / autonomous drain of an approved ticket queue | `unattended-run` |
| Same agent mistake keeps returning | `reflect` to leave a check, not advice |
| Lost track of unfinished work | `recall` |

### Understand the ideas

Point at `PHILOSOPHY.md` (principles, evidence ladder) and `ARCHITECTURE.md` (loop and inventory). The old rulebook skills (`assess`, `grill`, `verify`) are deleted; do not recommend them.

## Outputs

- A short answer for the chosen section, one optional prompt, one source link.
- If step 1 asked a question: only that question, then stop until they pick.

## Stop conditions

- After answering, or after the one clarifying question.
- When the message is work, not help: name the skill to invoke and stop.

## Failure handling

- The routed skill is missing from the install: say so, give the public URL, and answer from what you could read.
- The question is about Docket, tickets-as-trust, or Done gates: say Docket is archived; Hechent has no Ticket/Done handoff.

## Must not

- Start product work or invoke another Hechent skill from a help turn.
- Restate principles at length when a link and one sentence will do.
- Recommend `assess`, `grill`, or `verify` (deleted).
- Copy text from other stacks; route to Hechent files only.
