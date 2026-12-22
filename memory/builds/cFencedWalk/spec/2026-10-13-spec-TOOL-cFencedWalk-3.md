# TOOL-cFencedWalk-3 — the memory-tree scaffold seeds its registries from this tree's files, never from a nested checkout's

**Status:** INPROGRESS · rev-2 · 2026-10-13 · node c · Tier-1 · base 2b852f5f · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md](../build/2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md) | journal | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |
| [2026-10-13-prompt-TOOL-cFencedWalk-1-brief.md](../prompts/2026-10-13-prompt-TOOL-cFencedWalk-1-brief.md) | research | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-4 |
| [2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md](../prompts/2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md) | research | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |
| [2026-10-13-review-TOOL-cFencedWalk-1-2-3-4-diff-review-round1.md](../reviews/2026-10-13-review-TOOL-cFencedWalk-1-2-3-4-diff-review-round1.md) | diff-review | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-4 |
| [2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md](../reviews/2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md) | diff-review | TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 |

<!-- /gen:spec-records -->

## 1. Goal

`adopt-memory-tree.sh --scaffold` seeds `readme-contract.txt` and `method-carriers.txt` from
`git ls-files` plus a `find .` fallback, because the runbook scaffolds before the first commit. The
fallback descends into every checkout an adopter parks inside its tree, so a scaffold run in a
primary tree with linked worktrees seeds carrier rows for other checkouts' files. Both seeds read one
listing that drops every path under a nested checkout.

## 2. Scope (IN)

- **S1** — One listing, `read_tree_files`, defined once above both seeds: every `git ls-files` path,
  then every file `find .` reaches outside `./.git/`, sorted and de-duplicated, minus every path
  under a directory below the root that holds its own `.git` entry, a file (a linked worktree) or a
  directory (a clone). The two inline copies of that pipeline become calls to it. Observed by AC1.
- **S2** — An arm in `tools/memory-tree/check-memory-hygiene.test.sh` scaffolds a fixture holding a
  real linked worktree at `.claude/worktrees/x/`, and asserts the carrier row for the root's own file
  is seeded and the row for the worktree's copy is not. Observed by AC1.

## 3. Non-goals (OUT)

- No change to which files count as carriers, or to the readme-contract predicate, which is already
  anchored at `^<memory>/builds/` and cannot reach a nested checkout.
- No prune by the name `.claude/worktrees`: the predicate is the `.git` entry, wherever it sits.
- No other walk in the kit changes; the root-walk survey is `TOOL-cFencedWalk-4`.

### Edges

none

## 4. Design

The nested roots are found once, with `find . -mindepth 2 -name .git -prune`, each reduced to its
directory with a trailing slash. The listing filter is an `awk` prefix test that reads that set from
the environment, never through `-v`, which would process the backslash escapes a path may carry.
A nested checkout is still walked once by the probe that finds it; only its paths are dropped. The
root's own `.git` sits at depth 1 and is never a nested root.

### Files touched (estimate)

- `tools/memory-tree/adopt-memory-tree.sh`
- `tools/memory-tree/check-memory-hygiene.test.sh`

## 5. Acceptance criteria

- **AC1** — When a fixture tree holding a tracked `notes.md` that names the build method, and a
  linked worktree of it at `.claude/worktrees/x/`, is scaffolded, `method-carriers.txt` carries a row
  for `notes.md` and none for the worktree's copy.
  Red when: either seed reads the unfiltered `find .` again (observed red against the BASE
  scaffolder before the change), or the filter drops the root's own files too (the control row is
  missing).

## 6. Gates

`memory-hygiene self-test` · `policy fixtures`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 · a scaffold fixture with a linked worktree at .claude/worktrees/x · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-10-13 · initial draft.
- rev-2 · 2026-10-13 · S1 names the listing `read_tree_files`: the lexicon canon reads `read`, not `list`, for pulling records from a named source.
