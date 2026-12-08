# 0004: Docket stays a separate product and is an optional trust layer

**Status:** Superseded, 2026-12-07, by [ADR 0006](0006-docket-dissolves-on-redundancy.md). Docket is archived; Hechent no longer integrates with it.

## Context

The same developer maintained Docket (`victornasar/docket`), a kit that made one unit of agent work trustworthy: a human-approved Ticket before code, Evidence bound to the worktree by mechanical gates, an independent read-only Review, and Done as an evidence-backed state.

Hechent made agents better at the engineering itself. The two touched at tickets, verification, and review.

## Decision (historical)

Hechent and Docket remained separate repositories and separate products while both were active. Hechent owned capability; Docket owned contract trust. Neither imported the other's code.

## Why (historical)

Independence of the check, different change rates, and each standing alone.

## Supersession

ADR 0006 dissolves Docket and removes the integration surface from Hechent. Do not revive Ticket / gates / Done inside Hechent.
