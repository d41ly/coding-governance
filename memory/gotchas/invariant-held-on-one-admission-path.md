---
name: invariant-held-on-one-admission-path
description: an invariant one admission path enforces is silently absent on every other path into the same resource, and the spec that states it reads as covering them all
kind: class
universal: false
cause: logic
language: python
platform: any
from: none — names its review by build and round, not by a review record and finding
gate: run-gates turnstile
---

# The rule held where it was written

## Symptom

A resource has several ways in. A unit adds an invariant to one of them, and its spec states the
invariant for the resource. The other paths admit as before, so the invariant fails there, and no arm
reaches them, because the arms were written against the path the unit changed.

## The instance

TOOL-aPairedSlots-5 kept one bar per worktree on the turnstile's slot claim in
`tools/run-gates/run-gates.sh`. The docs key TOOL-aPairedSlots-4 had added never asked, so a doc-only
bar ran beside its own worktree's holder (aPairedSlots closing review, M3).

It bit again in the shape audit, 2026-10-19
(`memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-shape-reviews-compared.md`). Four admission paths
in one design: the commit site's trailers covered the commit queue but not the lander's own commits; Codex hook trust
was surfaced at install but not on an update that changes a hook; the sha pin held for gov's workflow but not for
emitted CI; and the epoch fenced a take-over but not a supervisor restarted on the same node.

## Where it bit

TOOL-dRenderedAnchor-1 gave `render_agents.py`, one of two readers of the role index, a `misplaced`
verdict, while check-wiring's session-start roles arm read the same index and still called the
install ok with a note asking for a kit already installed (its closing review round 1, L3, id 6).
TOOL-dRenderedAnchor-2 named the one reader that gives the verdict in `help/roles.md` and pointed
check-wiring's note at `adopt-roles.sh --check`, rather than adding a shell twin of the marker test.
No gate here holds the two readers to one verdict.

It bit in the recovery texts of an unattended run, 2026-12-23 (aCountedHours closing review of units 36 to 39, round 2,
M3). Every finished pass owes its checks, and the order to start them rode on the builder's return. A pass brought back
after a session died has no return, so `tools/unattended/VERBS.template.md` merged it and started no check.

## The remedy

When an invariant is added, list every admission path, the claim, the docs key, nesting and any
fail-open among them, and give the audit a column per path, so a new path shows an empty cell.

## Gating

Gated by `tools/run-gates/run-gates.turnstile.test.sh` arm 46, for the docs key only.
