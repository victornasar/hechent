---
name: restate
description: Say back what the user wants in your own words, grounded in the repo, with the expert terms for it and the considerations they have not raised, then turn the agreed version into a prompt ready to run. Use when the user asks to restate, to check you understand, or to turn a rough idea into a clear request before work starts.
disable-model-invocation: true
---

# Restate

Turn a rough request into a shared, precise statement of intent in one round, so the work that follows builds the right thing.

## When to use

- The user asks you to restate their goal, check your understanding, or sharpen an idea before handing it off.
- The user describes something they want but says they lack the words for it.

Not for:

- Settling specific open decisions in a design already understood: ask the few that matter, or use `arena` when the human should pick by example.
- Requests whose intent is already precise: do the work.

## Inputs

- The user's request, in their words.
- The repository, if there is one. Without one, ground claims in the request alone and say so in the brief.

## Procedure

1. **Ground.** Search the repo for the nouns and verbs in the request: the modules, data, and commands it names or implies. Done when you can point each part of the request at a file, or have found that it does not exist yet.
2. **Write the brief** in this shape, each line short:
   - **Goal:** the outcome in one sentence, in the user's terms.
   - **Problem:** what hurts today without it, and for whom.
   - **Done looks like:** observable results a check could confirm.
   - **Words:** the established terms for what they describe, including terms from neighboring fields that solved the same problem, each with one line on what it means here.
   - **Bar:** one thing a top practitioner in this field would insist on that the request skips, with a recommendation (deeper quality, not a bigger scope).
   - **Raw start:** the undigested material to begin from (source file, data, measure, failing case) instead of a pre-digested summary.
   - **Proof other than us:** what outside this agent and the user would show the result is right (command, metric, user path, external record).
   - **Not yet considered:** two to four points the request does not address that change what gets built. Each cites a file, a constraint, or the request, and carries a recommendation.
   - **Out of scope:** what you would not build.
   - **Assumptions:** what you would assume if told to go now.
   Done when Bar, Raw start, Proof other than us, and every Not yet considered line cite something and carry a recommendation where a choice exists.
3. **Ask once:** "Correct anything, or say go." Done when the user replies.
4. **Fold in the reply.** Update the brief. If the reply changes the Goal, repeat step 2 for the changed parts only. Done when the user has not contradicted the current brief.
5. **Write the ready prompt:** a self-contained request a fresh agent could act on without this conversation, built from Goal, Done looks like, Bar, Raw start, Proof other than us, the resolved points, Out of scope, and Assumptions, using the agreed Words. Tell it to prototype choices an experiment can settle and recommend from what it observed; leave preference-only choices for the user. Done when it names no context only this conversation holds.

## Outputs

- The brief (step 2), shown to the user.
- After agreement, the ready prompt in a fenced block, for the user to run or hand to a ticket.

## Stop conditions

- The user says go: deliver the ready prompt and stop. Building is a separate request.
- Grounding shows the request rests on a false premise: report what you found in place of the brief, and stop.

## Failure handling

- No repository or the relevant code is absent: write the brief from the request, mark each point under Not yet considered as ungrounded, and say so.
- The user answers only part: keep the unanswered points as stated Assumptions in the ready prompt.

## Must not

- Start building, or edit files.
- Ask a question the repository answers.
- Fill Not yet considered, Bar, or Raw start with generic concerns (tests, docs, performance) that cite nothing.
- Widen scope under Bar; deepen the same goal.
- Run more than one round unless the user changes the Goal.
