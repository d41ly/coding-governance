# TOOL-dSteadyHold-5 — the branch-reconcile selftest green: one path spelling under an 8.3 TEMP

**Status:** CLOSED · rev-1 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · closes TOOL-dTrueNorth-102

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md) | log | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 |
| [2026-12-23-build-TOOL-dSteadyHold-5-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-5-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyHold-5-deviation-16.md](../build/2026-12-23-build-TOOL-dSteadyHold-5-deviation-16.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-5-deviation-17.md](../build/2026-12-23-build-TOOL-dSteadyHold-5-deviation-17.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-5-deviation-18.md](../build/2026-12-23-build-TOOL-dSteadyHold-5-deviation-18.md) | deviation | — |

<!-- /gen:spec-records -->

## 1. Goal

The daily held job's run 51049694464 reds 22 of the branch-reconcile selftest's 86 executed assertions
at dcfa9270, under its floor of 98. The runner's `TEMP` is the 8.3 short form `C:\Users\RUNNER~1\...`,
and git reports every worktree under the long form `C:/Users/runneradmin/...`. Every red compares the
two spellings of one directory, so this unit gives the suite's fixtures the one spelling git uses.

## 2. Scope (IN)

The held-step log is `held_branch-reconcile_selftest.txt` under the build's scratch `jobs/` folder, read
at writing time. Its counts are PINNED to that log.

- **S1** — `build_dir` in `tools/branch-reconcile/selftest.py` returns its `tempfile.mkdtemp` directory
  resolved to its final path, so every fixture path the suite builds, every expected row and every
  `key(...)` is spelled as git spells it. Observed by AC1.
- **S2** — The census arm's rows match, so `arm_census` no longer raises `KeyError` on
  `('worktree/sibling', 'C:/Users/RUNNER~1/...')` and the arms after it run. The suite then executes
  at least its floor of 98 assertions. Observed by AC2.
- **S3** — The 20 other failing checks go green with S1 and no edit of their own: the six `content:`
  checks, the three `write:` checks, the two `keeps:`, the two `leased:`, the three `probe-negative:`
  and one each of `unread:`, `foreign:`, `submodule:` and `minor: AC2`, beside the census row arm.
  Each reads a row by a key spelled from `build_dir`, so each missed its row and read `absent`.
  Observed by AC3.

## 3. Non-goals (OUT)

- The `owned_tempdir_py` block in `selftest.py`. It is a byte-identical inline copy, gated, and a change
  there moves every carrier of it; S1 resolves the one directory this suite builds its fixtures under.
- `branch_reconcile.py`. Its temp classifier already compares `os.path.realpath` of both sides
  (`tools/branch-reconcile/branch_reconcile.py#derive_location`), so the product is not what reds.
- The log's first line, `the recovery manifest could not be written ... [WinError 183]`. It is the
  `minor: AC6` arm's planted refusal, a file where the manifest directory goes, and that arm passes.

### Edges

none

## 4. Design

`build_dir` (`tools/branch-reconcile/selftest.py@21c16cb30ed7`, at `def build_dir`) returns
`pathlib.Path(tempfile.mkdtemp(prefix="br-selftest-"))`. Under the held step,
`init_owned_tempdir` points `tempfile.tempdir` at a directory under `tempfile.gettempdir()`, which is the
runner's 8.3 `TEMP`. Git resolves the path it records for each worktree, so
`git worktree list --porcelain` and every row `branch_reconcile.py` prints carry the long form. The
suite's expectations are built from `str(repo)`, `str(sib)` and `key(p)`, all from `build_dir`.

`pathlib.Path.resolve()` on Windows resolves through the final path name, which expands an 8.3
component: `C:/PROGRA~1` resolves to `C:\Program Files`, probed at writing time. Resolving once in
`build_dir` gives every derived path the long form, so the suite spells one directory one way, as git
does. On a host with no short names the call returns the same path.

The log's first line is not a red. `minor: AC6` writes a file named `recovery-manifests` where the
directory goes and wants exit 2 with nothing deleted (`selftest.py@21c16cb30ed7:1192`), and
`write_manifest`'s `base.mkdir(... exist_ok=True)` raises `FileExistsError` over a file. The line is
that arm's evidence, printed on stderr ahead of the buffered stdout.

### Files touched (estimate)

- `tools/branch-reconcile/selftest.py`

### Alternatives rejected

- Folding case and short names in `key(...)` at each arm. Nine arms build the lambda, and the next arm
  would build it again; one resolve in `build_dir` closes the class for every arm.
- Resolving inside `init_owned_tempdir`. It is a gated inline copy of a shared block, and the class is
  this suite's comparisons, not the scratch root's ownership.

## 5. Production-readiness checklist

- security — N/A: fixture paths in a temporary directory; no write path or surface moves.
- perf / scale — N/A: one path resolution per fixture directory.
- error / empty / loading states — N/A: no state the product reads changes.
- observability — the floor line, `executed N assertions, under its floor`, reads the count S2 restores.
- risks — a host whose temp root is a symlink resolves to its target; git records the resolved path
  there too, so the two still agree.
- testing — AC1 to AC3 are direct runs of the suite's arm functions under a short-form `TEMP`.
- migration — N/A: no stored shape changes.
- user docs — N/A: no adopter-facing behaviour changes.

## 6. Acceptance criteria

- **AC1** — When `build_dir()` runs with `tempfile.tempdir` set to the 8.3 spelling of a writable
  directory, the path it returns holds no `~` component.
  Red when: `build_dir` returns the unresolved `mkdtemp` path.
  fixture: a writable directory with a long name on a volume that keeps 8.3 names, which
  `fsutil 8dot3name query` reports; its short spelling is read back from `cmd`.
- **AC2** — When `arm_census()` runs in a process whose `TEMP` and `TMP` are that 8.3 spelling, it
  raises nothing and its row check reads equal.
  Red when: S1 is reverted.
- **AC3** — When each `arm_` function of the suite file that holds a failing check is called alone,
  under that `TEMP` and after `init_owned_tempdir`, each prints no `FAIL` line.
  Red when: an arm keeps a key spelled from an unresolved path.
  permission: the whole selftest is a held suite, the owner's `slow suites:`; one arm function at a time is the pass's probe.

## 7. Gates

`branch-reconcile selftest` · `memory hygiene` · `lexicon naming predicates`

The close runs the bar once. The branch-reconcile selftest is a held suite: it runs only on the owner's
typed `slow suites:`, and until then it is named owed. No arm is new, so no `New arm:` line is owed.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the held-step log of run 51049694464 and the code at e0f261ed.

## 10. Reuse audit

The seam is `build_dir`, changed in place, and `derive_location`'s existing `realpath` comparison, which
it mirrors. Beyond them, no existing seam fits: the suite has no other root every fixture path derives from.

Recall terms used: "why do the records kits' held self-test suites red on the daily held job runner"
--terms "held self-test red daily job runner environment 8.3 TEMP MSYS TMPDIR fixture stale arm"
