# TOOL-dWellOiledMachine-11 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-11
**Caused-by:** TOOL-dWellOiledMachine-11

The builder ran no merge bar, no self-test suite and no gate leg in this pass, except the naming lexicon. The
criteria were observed on 2026-12-07 at base `217ec8ad5`, over the pass's working tree, and re-observed at the
rev-8 re-dispatch's base `42b2aaf68` over the same code, every plant holding again. The evidence is the unit's
own CLI, `python workspace.py --fixture` from the runtime kit's folder, whose six plants each build a bare remote
and its clones under `%TEMP%`; branch-reconcile's CLI over a scratch repository under `%TEMP%`; and
`leg_factory.py --check`. The whole fixture read 55.3 s and 54.4 s by direct CLI on node a (PINNED 2026-12-07).

The `arm_leased_workspace` arm added to `tools/branch-reconcile/selftest.py` was written but not run; the same
two observations were made on branch-reconcile's CLI instead, under AC7 below.

Owed to the main loop at the close:
- the two `New arm:` lines' RED-first observations: the workspace plants against an allocator branching from the
  default branch, a queue without its lock, a release without the ancestry check and a sweep without the lease
  read; and `arm_leased_workspace` against the base `derive_action`
- the legs section 7 lists, and `runtime workspace fixtures`, the leg this unit declares, which section 7 names
  under its leg line at rev-8

The lexicon pin was raised in the rev-8 pass: the four spec-fixed names `allocate_workspace`, `integrate_unit`,
`sweep_workspaces` and `enqueue_commit` lead with no declared verb, so `VERB_OFFENDER_PIN` moved 1459 to 1463
(DERIVED: `python tools/lexicon/lexicon.py`), as `hold_lock` arrived at TOOL-dWellOiledMachine-12, and the
lexicon then printed `lexicon OK`.

**Evidences:** TOOL-dWellOiledMachine-11
- AC1: `--plant values` allocated `TOOL-fx-1` and `TOOL-fx-2` under `shared` at `_build` on `gov/fx/_build`;
  under `per-unit` at `TOOL-fx-1` and `TOOL-fx-2` on `gov/fx/TOOL-fx-1` and `gov/fx/TOOL-fx-2`, each branch's
  merge-base with the build branch its tip, which is one commit past `main`; under `parallel-only` the two
  order-1 units per-unit and `TOOL-fx-3` at `_build`. Every allocation's record named its returned path.
- AC2: `--plant workspace` made `agent-a` and `agent-b` scratch directories apart, outside the tree; a
  `core.hooksPath` planted in the workspace's worktree config refused the allocation naming both values; a
  CRLF blob under a renormalising `.gitattributes` printed `workspace — refused · fresh tree dirty · 1 path(s)`
  and left no directory and no registered worktree.
- AC3: `--plant queue` ran forty `enqueue_commit` calls two at a time in `_build`: 40 of 40 commits hold only
  their own path under the `gov-act` committer, 0 refused, 0 `index.lock`, no `push-main-active`.
- AC4: `--plant integrate` printed `integrate — refused · TOOL-fx-3 · TOOL-fx-1 at order 1 holds a finished,
  unmerged branch`; `release — refused · gov/fx/TOOL-fx-1 holds 2 commit(s) gov/fx/_build lacks` before its
  merge and exit 0 after; and `integrate — refused · TOOL-fx-2 · memory/DECISIONS.md is a shared record`.
- AC5: `--plant second-node`: B's release exited 1 before the merge, 1 after A merged and pushed but before B
  fetched, and 0 after the fetch; the remote's build branch is A's merge commit.
- AC6: `--plant sweep` reaped `TOOL-fx-1` (lease released), `TOOL-fx-4` (a clean merged worktree no record
  names) and `stray`, with `TOOL-fx-1`'s scratch directory; it kept `TOOL-fx-2` (lease live) and `TOOL-fx-5`
  (dirty) and printed no line naming the hand-made `.claude/worktrees/hand`.
- AC7: branch-reconcile's report over a merged sibling worktree read `remove worktree`, and with a record under
  `<git-common-dir>/gov/workspaces/fx/` naming its path read `keep (a leased workspace)`.
- AC8: `grep -n -A16 "runtime workspace fixtures"` over the runtime kit's `kit.toml` printed its `[[gate_leg]]`
  row with `enforces = ["principle.p5"]`; `leg_factory.py --check` printed `fresh · 241 legs` and exited 0.
