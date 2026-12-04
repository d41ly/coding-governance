# TOOL-aMendedHold-26 — the skeleton arm plants a junction where the node cannot make a symlink, so its outside-target check runs

**Status:** CLOSED · rev-2 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 25

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-prompt-TOOL-aMendedHold-26-1-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-aMendedHold-26-1-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-aMendedHold-26-2-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-aMendedHold-26-2-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-aMendedHold-26-revision-1.md](../prompts/2026-12-03-prompt-TOOL-aMendedHold-26-revision-1.md) | research | — |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `branch-reconcile selftest` passes every assertion it runs and still exits 1, because it
runs 95 and its floor is 96. The one that does not run needs a link to a directory outside the
worktree, and this node cannot create a symlink. The arm plants a directory junction there instead,
which the node can make and the product's contract names, so the assertion runs and the floor holds
unchanged.

## 2. Scope (IN)

- **S1** — `tools/branch-reconcile/selftest.py` gains a module-level function
  `seed_skeleton_links`, which plants the skeleton's links under a directory and answers whether a
  link to the outside target now stands: the two symlinks where the node makes them, else on win32
  one junction to the outside target. Observed by AC1.
- **S2** — `selftest.py#arm_remover` plants its links through that function, in both of the
  worktrees that hold a skeleton, and keeps its skip branch for a node that can make neither.
  Observed by AC1 and AC3.
- **S3** — `ASSERTION_FLOOR` stays 96, and `tools/branch-reconcile/branch_reconcile.py` does not
  move. Observed by AC2.

## 3. Non-goals (OUT)

- No change to the floor check or to what it counts. A skipped check stays uncounted.
- No edit to the product. `branch_reconcile.py#check_holds_file` already passes over a junction,
  and section 4 holds the probe.
- No removal of the skip branch. A POSIX node that refuses a symlink still records the check as
  skipped, as TOOL-dSweptBranches-17 specified.
- The line `the recovery manifest could not be written` in the leg's log is not a failure and is
  not touched. Section 4 says what prints it.
- No shared junction helper across kits, and no speed-up of the leg.

## 4. Design

### The reading, diagnosed

The leg was read alone on 2026-12-03 and printed four lines. The last reads `95 passed, 0 failed (95
assertions, floor 96)`, and the one above it reads `1 skipped, not counted`, naming `a skeleton
link's outside target survives — this node cannot create a symlink`.

The roster's first reading, the recovery-manifest line, is the product's refusal printed by an arm
that asks for it. `selftest.py#arm_minor` writes a file where the manifest directory goes
(`tools/branch-reconcile/selftest.py@c5daa4bcf742:1159`) and owes exit 2 with nothing deleted. That
check passes.

The failure is the floor (`tools/branch-reconcile/selftest.py@c5daa4bcf742:1357`). `arm_remover`
plants two symlinks inside a skeleton, one of them to a scratch directory outside the worktree
(`tools/branch-reconcile/selftest.py@c5daa4bcf742:663`). Where `os.symlink` raises, the arm appends
to `SKIPPED` and runs no check (`tools/branch-reconcile/selftest.py@c5daa4bcf742:705`). The floor
compares executed checks alone, so a node that skips one sits at 95.

The skip arrived with commit ddf8981fe, TOOL-dSweptBranches-17, and the floor rose from 92 to 96
with commit b7be73e43, TOOL-dSweptBranches-23, both on 2026-10-13. The count of 96 holds only on a
node that makes the symlink. Node `a` is Windows with no symlink privilege, so the leg cannot pass
there.

### Product or suite

The defect is in the suite. The product's rule is written for both link kinds: `check_holds_file`
passes over any reparse point as well as any symlink
(`tools/branch-reconcile/branch_reconcile.py@68954291a5f7:1056`), and its docstring says it follows
no link and no junction. The arm's fixture offers one of the two kinds, and that one is the kind a
Windows node without the privilege cannot make. A junction needs no privilege, and it is the link a
package store makes on Windows.

A probe on 2026-12-03 built the skeleton's path with one junction to an outside directory holding
`index.js`, then called the product's own `check_holds_file` and `run_rm` on it. The node refused a
symlink and made the junction. `check_holds_file` answered `False`, `run_rm` returned 0, the
skeleton was gone, and `index.js` survived. PINNED, measured on node `a`. So the check the arm skips
passes on this node once its fixture exists.

### The fix

The link planting moves out of the nested `build_skeleton_remover` into one module-level function:

```python
def seed_skeleton_links(d, outside):
    """Plant the skeleton's links under <d>. -> True when a link to <outside> stands."""
```

It tries the two `os.symlink` calls the arm makes today. On `OSError`, and only where
`sys.platform == "win32"`, it calls `_winapi.CreateJunction(str(outside), str(d / "store"))` and
answers `True`; a second `OSError` there, or any other platform, answers `False`. The remover
appends that answer to `linked`, as it appends `True` or `False` today.

Nothing else of the arm moves. The check `a skeleton link's outside target survives the removal`
then runs on this node, the count reads 96, and `SKIPPED` is empty. The arm's two neighbouring
checks, `an empty skeleton of links is removed` and `a skeleton holding a regular file is kept`,
run over a real link on Windows for the first time; the probe above covers the first, and the
second keeps a directory whose regular file decides it.

The function is module-level so a probe can call it without running the arm:

```python
import importlib.util, os, pathlib, sys, tempfile
spec = importlib.util.spec_from_file_location("br_selftest", "tools/branch-reconcile/selftest.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
base = pathlib.Path(tempfile.mkdtemp(prefix="sl-", dir=sys.argv[1]))
outside = base / "store"; outside.mkdir(); (outside / "index.js").write_text("x\n")
d = base / "skeleton"; d.mkdir()
got = m.seed_skeleton_links(d, outside)
link = d / "store"
print(got, os.path.islink(link) or os.path.isjunction(link), os.listdir(link))
m.remove_tree(str(base))
```

Saved under the run's scratch directory as `links-probe.py`, it takes one argument, an existing
directory to work in.

No help page moves. `help/` names no arm of this suite.

### Alternatives rejected

- Counting a declared skip toward the floor. The leg would go green while checking what it checks
  today, by an edit to its own floor check.
- Lowering the floor to 95, or a per-platform floor. Both lower what a node must run.
- Listing the leg for the owner as unable to close. A fixture the node can build exists, so the leg
  can close inside the rules.
- `cmd /c mklink /J`, the form `tools/govkit/selftest.py` uses. It spawns a process where the
  standard library has the call.

### Files touched (estimate)

- `tools/branch-reconcile/selftest.py`
- `memory/map/generated/symbols.json` — generated. The new module-level function changes the symbol
  inventory, and the pre-commit hook's freshness check refuses a stale one. The pass runs the
  codebase-map regen below after the edit and stages what it re-renders. Of the four files under
  `memory/map/generated/`, this is the only one that names the suite today; should the regen move
  another of them, the pass stages that one too.
- `memory/builds/aMendedHold/README.md` — generated. The hook re-renders this unit's roster row
  from the status header, as each sibling pass commit carries.

```
python tools/codebase-map/gen_map.py --write
```

## 5. Acceptance criteria

- **AC1** — When `python links-probe.py` of section 4 runs on node `a` with a work directory, it
  prints `True True ['index.js']`.
  Red when: the function has no junction branch, where it prints `False` first; at the base the
  suite has no such function and the probe raises `AttributeError`.
  - `fixture:` a win32 node that refuses `os.symlink`, which node `a` is. On a node that makes the
    symlink the same line prints through the first branch.
- **AC2** — When `grep -c '^ASSERTION_FLOOR = 96$' tools/branch-reconcile/selftest.py` runs, it
  prints `1`, and `git diff --numstat 41554698f -- tools/branch-reconcile/branch_reconcile.py`
  prints nothing.
  Red when: the floor is lowered or the product is edited.
- **AC3** — When the leg runs alone at the fix commit, it exits 0, its last line reads `96 passed, 0
  failed (96 assertions, floor 96)`, and no line of its log holds `skipped, not counted`.
  Red when: the junction is not planted, where the base reads 95 assertions and one skip.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `figure:` DERIVED. Both counts are read from the two runs' own last lines.

## 6. Gates

The main loop observes the first leg below alone at the close, by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`. It owes exit 1 at the base and exit 0 at the fix commit, with 96 assertions
against 95. Both readings land under `build/`. The unit adds and moves no arm: the check that was
skipped is the arm, and the floor is red at the base.

`branch-reconcile selftest` · `recall floor` · `recall floor arms`

The two recall legs are named because the generated files of section 4 sit under their guards. They
owe nothing red at the base, and the unit changes nothing they grade.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.
- rev-2 · 2026-12-03 · §4 · Files touched gains the generated symbol inventory, the codebase-map
  regen the pass runs, and the build README. Cause: the builder's divergence, recorded in
  2026-12-03-prompt-TOOL-aMendedHold-26-revision-1: the pre-commit hook refused the commit on a
  stale `symbols.json`. §6 · the leg line gains the two recall legs whose guards those generated
  paths trip. No scope item, criterion or design choice moved.

## 9. Reuse audit

The seam is `tools/branch-reconcile/selftest.py#arm_remover` and its `linked` list, which already
decides between the check and the skip; the unit gives it a second way to plant the link.
`tools/codebase-map/reuse_lookup.py "a fixture link to a directory outside the worktree on a node
that cannot create a symlink"` ranked the generic fixture builders of other suites and no link
helper. A search of `tools/` for junction makers found the same one-line standard-library call in
`tools/runlog/selftest.py` and `tools/run-gates/measure_legs.py`; each kit is copy-installed and
carries its own, so no shared helper exists to extend. Recall returned TOOL-dRenderedAnchor-7, which
states the rule this unit applies: a runner makes a junction without a privilege, and a skip there
is a gate that cannot go red.

Recall terms used: exit-scan trap exits.tsv opt-in refused inline parity resolve_python
guarded_write junction symlink skeleton coproc reserved leak-rows red twin
