---
name: make-idempotent
description: "Make a state-changing command or lifecycle step safe under crash and retry; prove a second run converges without double effects. Use when agents re-run setup, migrate, or sync steps, or when asked to make an operation idempotent."
disable-model-invocation: true
---

# Make idempotent

Leave an operation that ends in the same correct state however many times it runs and wherever a prior run stopped, with a check that fails if a retry corrupts or doubles an effect.

## When to use

- The user asks to make a command, migration, sync, or lifecycle step idempotent.
- Agents or CI re-run a step and create duplicates, half-applied state, or "already exists" failures.

Not for:

- Pure reads or build steps with no durable side effects.
- Collapsing two APIs into one: use `single-path`.
- Domain illegal states in types: use `shape-types`.

## Inputs

- A repository and the operation (script, CLI command, job, or function) to harden.
- A way to run it twice in an isolated environment (temp dir, test DB, worktree).

## Procedure

1. **Name the end state.** One sentence: inputs, durable effects, and what "already done" looks like. List side effects (rows, files, queues, external calls). Done when the list is complete.
2. **Show the failure mode.** Run or simulate a second invocation (or crash after the first side effect, then retry). Record what goes wrong today. Done when you have command output or a precise description of double-apply damage.
3. **Change the operation.** Prefer in order: upsert / if-not-exists, content-addressed writes, compare-and-set, explicit "already applied" no-op, idempotency keys for external calls. Keep the public command the same when possible. Done when a clean double-run reaches the same end state.
4. **Write the proof.** A test or script that: applies once, applies again (and optionally interrupts mid-way then retries), asserts end state once and no duplicate effects. Done when the proof passes on the fixed operation.
5. **Prove the proof.** In a scratch worktree, break idempotency (e.g. always-insert) and run the proof. Done when it fails, then restore; clean tree still passes.
6. **Wire the gate.** Put the proof on the normal test or verify command if it is not already. One `AGENTS.md` line naming the operation, that it is safe to re-run, and the test that covers it. Done when the line names the real test.
7. **Report.** Operation, old failure mode, mechanism used, proof command, proven break.

## Outputs

- The hardened operation and its proof test/check.
- The report from step 7.

## Stop conditions

- External side effects that cannot be made idempotent without a vendor feature (and none exists): stop after step 2 with the gap; propose the smallest wrapper (idempotency key store) and ask.
- The operation is a one-shot destructive that must not re-run: stop; recommend a different design (tombstones, explicit undo) rather than fake idempotency.

## Failure handling

- Double-run still drifts: the end-state definition is wrong. Tighten step 1 and fix before adding more retries.
- Proof cannot fail when broken: the assertions are weak. Assert on counts, hashes, or row identity, not only "exit 0".

## Must not

- Swallow errors to make a second run "succeed".
- Claim idempotent without a seen-failing proof.
- Commit.
