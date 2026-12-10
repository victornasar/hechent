# Reference review

What Hechent takes from each reference project, what it rejects, and why. Reviewed 2026-11-25. Re-read the sources at these versions to see what has changed since.

## Matt Pocock's skills

Version reviewed: `mattpocock-skills` 1.3.1 (installed Claude Code plugin).

**Taken**

- **Adaptive planning.** One-shot small work; grill when alignment is needed; wayfind when the work is too foggy for one session. Shaped early Hechent routing; the dedicated `grill` skill was later deleted ([ADR 0007](../adr/0007-delete-rulebook-skills.md)) in favor of `restate` / `arena` and levers.
- **Grilling as rounds over a decision frontier.** Ask every question whose prerequisites are settled, each with a recommended answer, then recompute. Facts are the agent's job; decisions are the human's.
- **Domain modeling discipline.** Challenge terms against the glossary as they are used, record resolved terms immediately, keep the glossary free of implementation detail. ADRs only when a decision is hard to reverse, surprising without context, and the result of a real trade-off.
- **Wayfinder's actual behavior** (not its name): name the destination first; the map is an index of decision tickets, not a store; tickets resolve decisions, not deliverables; deliberate "fog of war" for questions not yet sharp enough to ticket; out-of-scope is recorded separately and never graduates; one ticket per session; when the map clears it hands off to a spec instead of building.
- **Vertical-slice tickets with blocking edges,** and expand-migrate-contract for wide refactors.
- **Two-axis review**: standards and spec reported separately so one cannot mask the other.
- **Retro targets the environment, not the code**, and classifies mechanical violations (get a deterministic check) apart from judgment calls (get a written standard).
- **Context pointers and progressive disclosure** as the model for skill descriptions and `AGENTS.md`.
- **The contribution bar**: a change needs an observed failure, not a hypothetical improvement.

**Rejected or changed**

- Issue tracker as the default artifact store and a setup skill to configure it. Replaced by local Markdown ([ADR 0003](../adr/0003-local-markdown-artifacts.md)).
- `implement-spec`'s default of background implementer subagents for every ticket plus a merger subagent. Hechent parallelizes only genuinely independent tickets.
- Very long user-story lists in specs. Hechent's spec asks for requirements and acceptance criteria sized to the change.
- Mostly user-invoked skills. Hechent's skills route into each other, which requires model invocation.
- Verification is thin in Matt's flow ("run typecheck and tests"). Hechent adds verification levels and an evidence record.

## pstack (Poteto, mirror `backnotprop/pstack`)

Version reviewed: 0.15.48.

**Taken**

- **Root-cause rules**: ask whether the triggering state is legitimate before adding a guard; guards, retries, and swallowed errors are how bugs hide; fix the pattern, not the instance.
- **Attack the premise** when two fixes fail on the same assumption.
- **Prove it works** against the real artifact, not a proxy. Script the check when possible.
- **The evidence ladder** from `blast-radius` (said so, pointed at the line, reasoned, ran it, reproduced in the app), and the idea that a safe change is usually safe because of one fact, which should be proven by running code.
- **Encode lessons in structure**: the second time an instruction is written, make it a check instead.
- **Each principle names when it applies.**

**Rejected or changed**

- About fifty principle and utility skills plus a large router (`poteto-mode`) that every worker must read. Hechent keeps principles in one file and the skill set small. (The earlier rejection of user-invoked skills was reversed by ADR 0005; see below.)
- Multi-model "arena" and "swarm" workflows as defaults. Possibly useful for rare high-stakes reviews; not part of the core.
- "Minimize the diff" as a default. Hechent sides with root-cause fixes sized to the problem, which is sometimes larger than the minimal diff.

### Second review, 2026-12-06 (cursor/plugins `pstack/skills`), behind ADR 0005

**Taken**

- **Skills that generate project-local levers** (`create-verification-skill`, `create-formal-verification-skill`, `maintain-verification-skill`): the skill's output is a verifier for this repo, kept honest by a periodic pass. Basis for `make-verifier` and `maintain-verifier`. Formal maintain pass shaped `maintain-formal-verifier` (drift vs bug; mutation after update).
- **Blast-radius review** (`blast-radius`): one safety fact proven by running code, evidence ladder. Basis for Hechent `blast-radius` (lever-friendly optional lasting check; not a principle dump).
- **User-invoked by default**: nearly every pstack skill disables model invocation, so it costs nothing until reached for.
- **Restating intent and supplying vocabulary** (`in-your-own-words`, `reframe`): basis for `restate`. **Sharpen** (deeper not bigger: bar, raw material, methods, external proof) folded into `restate`'s brief rather than a separate skill.
- **Chat catch-up** (`ketchup`): plain-language wait list since the user's last message. Basis for Hechent `catch-up` (this-chat only; `recall` keeps git/PR state).
- **Decision trail for unattended work** (`show-me-your-work`): TSV rows with evidence pointers. Basis for Hechent `show-work` (optional artifact; explicitly not Ticket/gates/Done).
- **Build the lever** and **never block on the human for reversible work**: now principles in `PHILOSOPHY.md`.
- **Prose audited by blinded ablation** (`no-prose`): basis for the race and for cut rules on every skill.
- **Parallel candidates, pick and graft** (`arena`): planned `arena`, for decisions the human settles by example.
- **Mining transcripts for durable lessons routed to concrete edits** (`reflect`): basis for `reflect`, restricted to checks and tests.
- **Adversaries whose findings survive only when proven by a run** (`interrogate`): basis for `interrogate`.
- **Reconstructing working context from history and live state** (`recall`): basis for `recall`.
- **Formal-verification skill generators**: their target (the code where bugs cost most and tests reach least) shaped `make-formal-verifier`, with property tests for past bug classes living in `bugs-to-tests` first.
- **Correct recurring mistakes** (`correct`): architecture/types/lint/test before docs; prove on a past instance. Basis for Hechent `correct` (routes through tier-1 levers; does not edit Hechent skill files).
- **User-invoked stack help** (`poteto-help`): answer orientation questions, hand one prompt, cite the owning file, and do not start the work. Basis for `hechent-help` (Hechent inventory and setup only; map kept inside the skill folder so relative links stay portable).

**Rejected:** the principle skills (`principle-*`, about 25 of them; Hechent keeps principles in `PHILOSOPHY.md`), personal-style skills (`poteto-mode`, `automate-me`, `no-comments`, `unslop`, `bro`, `technical-writing`), the router every worker must read (`poteto-mode`), explainer stack (`how`, `why`, `teach`), playbook-when-stuck (`figure-it-out`), thin design sketch (`architect` — use `arena` / `shape-types` instead), and `swarm`. A help skill the user reaches for is not that router. Tier-1 architecture ideas from that gap later became lever skills `harden-boundaries`, `ban-patterns`, `shape-types`, `single-path`, `make-idempotent`, `delete-dead`, `isolate-state`, `shrink-surface`, and `one-owner` (checks in the target repo; not copied principle or `/no-comments` text). Tier-4 kept residual judgment thin: sharpen folded into `restate`; `catch-up` and `show-work` added as hypotheses with cut rules. Unattended overnight work is thin glue (`unattended-run` over `run-ticket` + `show-work`), not `figure-it-out` / `poteto-mode`; the harness owns the clock.

### Third review, 2026-12-10: UI without the human as bottleneck

Question: how does pstack get good UI without its author reviewing every screen? It ships no design-expertise skills. Its UI principles are two short user-invoked skills (`principle-experience-first`, `principle-exhaust-the-design-space`); the work is done by two `poteto-mode` playbooks (`prototype`, `visual-parity`), the verification skill, and video or screenshot proof. New designs are still judged by the human, from artifacts, once per decision.

**Taken**

- **Throwaway variants behind one switcher, screenshotted, with a recommendation** (prototype playbook): basis for `prototype`. Changed: built from the repo's real content and tokens, worst real case included, one sheet on disk, and a build request handed to `run-ticket`.
- **Image diff against a frozen baseline instead of judging by eye, with the baseline off limits** (visual-parity playbook): basis for `make-visual-baseline`. Changed: a standing check in the target repo rather than a migration playbook, stability proven by three clean runs, every check seen failing on planted breaks, and re-acceptance as a separate command scoped to named views.

**Rejected:** `principle-experience-first` as a principle or skill (scope trade-offs stay with the human; its checkable part, the details, becomes `make-visual-baseline`; its prototype line becomes `prototype`); `principle-minimize-reader-load` for UI (it is about code); `make-bot-ui` (webhook wiring, not design). UI design expertise (typography, hierarchy, composition) stays out of Hechent; tasteskills is a separate, opt-in repo with its own evals.

### Lauren Tan / AIE talk and follow-up (2026-12-07)

**Taken**

- Prefer naming concrete techniques over "software factory," which no longer distinguishes a practice from ordinary software engineering. Matches Hechent dropping the metaphor.
- Outcome framing: speed with quality comes from hardening the environment (codebase + verification), not from a factory product. Stated as Hechent's ethos in `PHILOSOPHY.md`.
- **Inverse trust pyramid** (invest base-up): (1) codebase + static/deterministic constraints, (2) runtime and formal verification, (3) thin prose/judgment. Mapped into Hechent's [Where facts come from](../../PHILOSOPHY.md#where-facts-come-from) in Hechent's words — not adopted as a "Poteto Pyramid" brand in product docs.
- Codebase as agents' primary input; bad patterns and debt reproduce under volume. Maintain clean foundations and guardrails so new changes stay healthy — stated in `PHILOSOPHY.md` without a "gardeners / weeds" product metaphor.
- Mistake → deterministic check and/or design that eliminates the class of error (not only a one-off fix); human review shrinks to verification artifacts; agents merge most of their own work when the base holds. Strengthens [Encode lessons in structure](../../PHILOSOPHY.md#encode-lessons-in-structure) and [Review the engineering system itself](../../PHILOSOPHY.md#review-the-engineering-system-itself) — every correction improves the system (`reflect` is the tool).
- Nuance → slop: APIs that need rare judgment (her example: `useEffect` in product UI) get banned or redesigned so agents cannot misuse them; folded into the same principle, not a React-specific Hechent rule.
- Directory structure as context: strict folders plus dependency/lint rules that block cross-imports (her example: electron-renderer vs electron-main, including types) so agents cannot pull the wrong process into the UI; folded into codebase/static constraints, not an Electron-specific Hechent rule.
- Comments / markdown as escape hatches: agents justify patches there (her example: `setTimeout` / rAF / idle to paper over an architecture clash); comments stale and unenforceable. Hechent **bans justifying code comments** and encodes real constraints as checks ([Encode lessons in structure](../../PHILOSOPHY.md#encode-lessons-in-structure)). pstack's `/no-comments` skill (Comment Sicko + architect) is not copied; ideas only.
- Rules and skills as temporary bugfixes for model behavior that stronger models absorb: already [Skills expire](../../PHILOSOPHY.md#skills-expire).
- Programming language choice as part of the agent harness: noted; Hechent does not add a language principle from this.
- Formal methods (TLA+, Lean) can find real distributed bugs and are hard to keep in sync with code: shapes `make-formal-verifier`, preferring property tests (`bugs-to-tests`) before model checkers. Treat as another environment layer, not a default for every feature.
- **Verification first / majority tokens on proof:** agents claiming "it works" is not evidence; human review inspects artifacts; reusable runtime drivers + feature vocabulary cut re-derivation. Stated in ethos and [Evidence before explanation](../../PHILOSOPHY.md#evidence-before-explanation).
- Runtime verification skill generator → Hechent `make-verifier` (feature map as data + doctor + one command; not a project-local skill file). Formal verification skill generator → Hechent `make-formal-verifier` (tool chosen by the question; mutation-proven; property tests first when they suffice).
- Property-based UI testing: useful in target repos when a concrete need appears; no Bombadil skill until an eval demands it.
- Operator-facing charts of formal results (TLA+/Lean → Mermaid, shortest bug paths) → Hechent `statechart`, paired with `make-formal-verifier`. pstack's toolchain scripts are not copied.

**Rejected:** Treating "factory" as a useful product category; using "Poteto Pyramid" or "gardeners / weeds" as Hechent's public metaphor (keep levers / evidence ladder / cut rules); copying pstack's `/no-comments`, `create-verification-skill`, `create-formal-verification-skill`, or `statechart` scripts/text; a rigid 70% token quota; expanding a residual-size debate into new principles. Cut rules decide whether a judgment skill earns its keep. Hechent later deleted its own rulebook skills (`assess`, `grill`, `verify`) when the deferred race could not run ([ADR 0007](../adr/0007-delete-rulebook-skills.md)), matching expire-dead-prose over keeping starved inventory.

## rstack (`michaelshimeles/rstack`)

Version reviewed: default branch, 2026-11-25.

**Taken**

- **Proportional evidence**: recordings for interactive flows, scripted captures for headless UI, output pairs for CLI and API changes, content checks for docs. No manufactured evidence.
- **Capture the failure before fixing it, then the success after.**
- **Worktree hygiene**: check for an existing assigned worktree before creating one; worktrees do not isolate ports or databases; never reuse another task's branch.
- **External review loop with explicit stop conditions**: an iteration cap, a timeout, an unavailable integration. Report the actual state instead of claiming success.
- **Assertion statuses** include `untested` with a reason; never skip silently.

**Rejected or changed**

- A worktree for every edit, including small documentation changes. Hechent isolates when isolation buys something.
- A fixed review score target (5/5 with zero findings) as the ship gate. Hechent triages each external finding on its merits, fixes valid ones, and explains rejections; a false positive is not fixed to raise a score.
- A heavy screen-recording toolchain as the default evidence path. Proof uses the harness and project verify commands (`proof-review`, repo levers), and says when runtime verification is unavailable.
- A service layer as the default architecture. Hechent introduces boundaries when the code needs them.

## Docket (`victornasar/docket`) — archived 2026-12-07

Was a sibling trust product (Ticket, gates, Done). Dissolved under [ADR 0006](../adr/0006-docket-dissolves-on-redundancy.md); GitHub repo archived. Historical influence: prefer mechanical evidence over prose; keep capability separate from any future independent gate. Do not re-absorb Ticket/gates/Done into Hechent.

## Not yet reviewed

- Matt Pocock's video on the workflow (`jVBlkOF8sHk`). The skill sources were sufficient so far.
