# TOOL-dRedeemedHarness-5 — a pass-tree merge leaves no python bytecode, so the next merge finds a clean tree

**Status:** CLOSED · rev-2 · 2026-12-25 · node d · Tier-2 · base ecaffd7a · streams tooling · order 5 · closes TOOL-dTrackedAtlas-17

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dRedeemedHarness-5-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dRedeemedHarness-5-acceptance-ledger.md) | journal | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-5-deviation-17.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-5-deviation-17.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-5-widen-3.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-5-widen-3.md) | widen | — |
| [2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md](../prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md) | research | TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md](../reviews/2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md) | diff-review | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |

<!-- /gen:spec-records -->

## 1. Goal

`pass-tree.sh --merge` runs the run-gates kit's `regen.py`, which imports a sibling module, and python
then writes `__pycache__/` beside it. In a tree that does not ignore that folder, the first merge
succeeds and dirties the tree, and the next `--merge` refuses the dirty tree. This unit makes the tool
start every python with bytecode writing off, and makes its suite able to see the defect on any host.

## 2. Scope (IN)

- **S1** — `tools/unattended/pass-tree.sh` exports `PYTHONDONTWRITEBYTECODE=1` before it sources the
  driver. Every python the tool starts inherits it: the driver's readers, `regen.py`, each generator
  `regen.py` runs, and a commit hook. Observed by AC1 and AC2.
- **S2** — `tools/unattended/pass-tree.test.sh` unsets `PYTHONDONTWRITEBYTECODE` and
  `PYTHONPYCACHEPREFIX` in its prologue, before any tool call, so a host that sets either cannot hide a
  bytecode write. Observed by AC3.
- **S3** — One arm in that suite's T1 block reads `git status --porcelain` between pass 2's merge and
  pass 3's, and wants it empty. It names the cause where pass 3's refusal names only the effect.
  Observed by AC3.
- **S4** — The texts. Section 4 of the header of `tools/unattended/pass-tree.sh` and the pass-tree
  paragraph of `tools/unattended/README.md` each say in one sentence that the tool writes no python
  bytecode. Observed by AC4.

## 3. Non-goals (OUT)

- No loosening of the clean-tree refusal. It is what makes a failed merge's restore exact.
- No `__pycache__/` ignore rule in the suite's fixture. It would hide the defect from the one tree that
  shows it.
- No change to `tools/run-gates/regen.py` or to the lander's `run_regen`. Neither carries an ask of this
  build.
- No sweep of a `__pycache__/` an earlier run left. The refusal names it, and removing a file the tool
  did not make is outside its contract.
- No kit version move, which the landing's mint makes.

### Edges

- **hands-off** external — the ask closes when `unattended pass-tree selftest` is green on the daily
  held job at the default branch's tip. That run comes after the landing.

## 4. Design

### Evidence

- `tools/unattended/pass-tree.sh#run_pass_tree_regen` runs `"$py" "$ROOT/$dir/regen.py" --write` with the
  environment it inherited.
- `tools/run-gates/regen.py#resolve_bash` loads `profile_bar.py` through `spec_from_file_location`, which
  writes `__pycache__/profile_bar.cpython-315.pyc` beside it. It is reached for any generator whose
  command starts with `bash`, as the fixture's does.
- `tools/unattended/pass-tree.sh#cmd_merge_tree` reads `git status` with untracked files included and
  refuses when it lists anything.
- The daily held run 51577803004 prints `?? tools/run-gates/__pycache__/` at the first clean-tree arm.
  Every later failure in that suite is that refusal, or a count or a commit it left missing.
- The defect is invisible on a host that sets the variable, as node d's agent shells do.

A probe on 2026-12-24 built the suite's own fixture up to pass 3 in scratch and merged passes 2 and 3
with the shipped tool. The export of S1 puts the tool in the second row's environment.

| `PYTHONDONTWRITEBYTECODE` | Pass 2 | Status after it | Pass 3 |
|---|---|---|---|
| unset | exit 0 | `?? tools/run-gates/__pycache__/` | exit 1, the clean-tree refusal |
| `1` | exit 0 | empty | exit 0, `README.md` and `fx-out.txt` re-rendered |

### The change

One line goes in directly under `set -u`, above the line that sources the driver:

```bash
export PYTHONDONTWRITEBYTECODE=1
```

It sits above the source line because the driver's own readers start python before the clean-tree check
runs. A comment above it names the refusal it protects.

In the suite, `unset PYTHONDONTWRITEBYTECODE PYTHONPYCACHEPREFIX` joins the existing
`unset GIT_GRAFT_FILE` after the driver is sourced. The new T1 arm sits after pass 2's parent arms and
before pass 3's `run_tool` call.

### Inventory

The unit mints no function, file or key. The environment variable is python's own.

### Files touched (estimate)

`tools/unattended/pass-tree.sh` · `tools/unattended/pass-tree.test.sh` · `tools/unattended/README.md` ·
`memory/project/untouched-long-blocks.txt` · `memory/project/shell-role.txt` ·
`memory/builds/dRedeemedHarness/build/2026-12-25-build-TOOL-dRedeemedHarness-5-widen-3.md`

A comment block a change touches may hold twelve lines, and S4 edits the tool's header, so the header becomes
eleven blocks of at most that and its row leaves the long-block ledger. Each shell file is held at its
recorded count of code lines, and S1 and S3 each add one, so the widen record raises the rows of the tool and
of its suite by one each.

### Alternatives rejected

| Alternative | Why not |
|---|---|
| `-B` on the `regen.py` call | The flag does not reach the generators `regen.py` starts, and each may import a sibling |
| `sys.dont_write_bytecode` in `regen.py` | Covers that one process, and neither its children nor the driver's readers |
| Removing `__pycache__/` after the regeneration | It would delete a folder the tool cannot prove it made |

## 5. Production-readiness checklist

- security — no new write path or input; the tool writes less than before.
- perf / scale — each merge recompiles a few small modules, which is under a second.
- error / empty / loading states — unchanged; a refused or failed merge restores as before.
- observability — the `left untracked` note no longer lists a bytecode file, so it names real strays only.
- risks — a generator that depends on a bytecode file would break; none is known, and python never needs one.
- testing — the probe of AC1 at the pass, and the suite on the daily held job.
- migration — N/A — no stored state changes.
- user docs — the kit's `README.md`, by S4; no page under `help/` describes this tool.

## 6. Acceptance criteria

- **AC1** — When a scratch fixture merges two passes that conflict on one generated output, by two
  `--merge` calls of `tools/unattended/pass-tree.sh` under `env -u PYTHONDONTWRITEBYTECODE`, both calls
  exit 0 and `git status --porcelain` prints nothing after each.
  Red when: the export is absent, where the second call exits 1 with the clean-tree refusal.
  fixture: a repository built in the run's scratch folder as the suite's prologue builds its own, holding
  `regen.py` and `profile_bar.py` and no ignore rule for bytecode.
- **AC2** — When `grep -n` reads `tools/unattended/pass-tree.sh`, the line
  `export PYTHONDONTWRITEBYTECODE=1` precedes the line that sources `unattended.sh`.
  Red when: the export sits below the source line, where a reader's import escapes it.
- **AC3** — When `grep -n` reads the pass-tree suite, the `unset` of `PYTHONDONTWRITEBYTECODE` precedes
  the first `run_tool --merge`, and one `git status --porcelain` arm sits between the merges of pass 2
  and pass 3.
  Red when: the prologue keeps the host's value, so the suite passes over a tool without S1.
- **AC4** — When `grep -c bytecode` reads `tools/unattended/README.md` and
  `tools/unattended/pass-tree.sh`, each count is at least 1.
  Red when: either text still omits the property a caller's clean tree rests on.

## 7. Gates

The suite `unattended pass-tree selftest` is owed. It runs on the daily held job, or at the close where
the owner's typed opt-in covers it. No pass runs it.

`memory hygiene`

New arm: tools/unattended/pass-tree.test.sh · covers AC1 · S1's export removed, which leaves `__pycache__/` after pass 2's merge · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-25 · §4 Files touched (estimate) · folds
  `2026-12-25-build-TOOL-dRedeemedHarness-5-deviation-17`: the tool's header is split into short comment
  blocks, and three more paths are written. No status, criterion label or criterion number moves.

## 10. Reuse audit

Probe result: no existing seam fits as a shared helper. No function in the driver, its library or
`tools/lib/` turns bytecode off for a process tree. The one-line idiom does exist and is what S1 repeats:
`tools/run-gates/adopt-run-gates.test.sh` exports the same variable, and
`tools/unattended/landing_run.py` sets it on its child's environment. The place it joins is the prologue
of `tools/unattended/pass-tree.sh`, and the arm joins the T1 block that already reads the tree's status.

Recall terms used: pass-tree regen __pycache__ clean-tree bytecode input-print kept-return label run_wf
rendered-prompts slug-class policy-reader
