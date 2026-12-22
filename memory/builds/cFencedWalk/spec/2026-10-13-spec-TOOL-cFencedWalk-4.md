# TOOL-cFencedWalk-4 — the root-walk class record carries the full survey of gov's tools, each walk classed by the question it asks

**Status:** INPROGRESS · rev-2 · 2026-12-22 · node c · Tier-1 · base 2b852f5f · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md](../build/2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md) | journal | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |
| [2026-10-13-prompt-TOOL-cFencedWalk-1-brief.md](../prompts/2026-10-13-prompt-TOOL-cFencedWalk-1-brief.md) | research | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 |
| [2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md](../prompts/2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md) | research | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |
| [2026-10-13-review-TOOL-cFencedWalk-1-2-3-4-diff-review-round1.md](../reviews/2026-10-13-review-TOOL-cFencedWalk-1-2-3-4-diff-review-round1.md) | diff-review | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 |
| [2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md](../reviews/2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md) | diff-review | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |

<!-- /gen:spec-records -->

## 1. Goal

The class record `memory/gotchas/a-gate-that-walks-the-repo-root-reads-other-worktrees.md` names two
walks from a partial survey at `6e8f8b1d`. This unit runs the survey over every tracked file under
`tools/` and `skills/` and records each hit as a question about the commit or about the disk, so the
next author of a walk can read whether a sibling already answers the same question safely.

## 2. Scope (IN)

- **S1** — The record's "Gated by" section carries the survey as one table: each hit's path and line
  at BASE, where it starts (the root, a declared subtree, or a path outside the repository), whether
  it can reach a nested checkout, and which question it asks. The predicate that found them is
  printed beside it, so a later survey re-runs the same one. Observed by AC1.
- **S2** — The record's Symptom paragraph names the attribution change in `TOOL-cFencedWalk-1`: such
  a red now reads ENVIRONMENT rather than OWN once the control runs, and the record says when it
  still reads OWN. Observed by AC1.
- **S3** — A walk that starts at the root, can reach a nested checkout, and asks a question about the
  commit is filed as an ask in this build's `BACKLOG.md`, one row per walk, never fixed here.
  Observed by AC1.

## 3. Non-goals (OUT)

- No code changes: a fix is an ask (S3), and the scaffold's walk is `TOOL-cFencedWalk-3`.
- No machine gate for the class; the record already says why a walk is legitimate on a disk question.

### Edges

none

## 4. Design

The predicate is `git grep -nE` over `tools` and `skills`, test files excluded, for `os.walk(`,
`.rglob(`, a `glob(` holding `**`, `recursive=True`, and a `find` whose first operand is `.` or a
root variable. Each hit is read at its line to name its start directory. A hit is "root and
commit" only when all three hold; the rest name why they are safe.

### Files touched (estimate)

- `memory/gotchas/a-gate-that-walks-the-repo-root-reads-other-worktrees.md`
- the build's own BACKLOG.md

## 5. Acceptance criteria

- **AC1** — When the survey predicate in S1 is re-run at this unit's commit, every hit it prints is a
  row of the record's table, every root-and-commit row names an ask id filed in
  this build's BACKLOG.md, and `python tools/memory-tree/gotchas.py --for-paths
  tools/gate-lint/ps-hygiene.py` still names the record.
  Red when: a hit is missing from the table, or a root-and-commit row names no ask.

## 6. Gates

`memory hygiene` · `recall floor` · `recall floor arms`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-10-13 · initial draft.
- rev-2 · 2026-12-22 · S1: the survey is re-run at the port: 66 hits where the first found 17, still one root-and-commit walk.
