# TOOL-dLinkedLibrary-61 — `--observe` kills the process tree at its bound and routes each run's output to a file

**Status:** CLOSED · rev-3 · 2026-12-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 7 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-61-deviation-611.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-61-deviation-611.md) | deviation | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-61-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-61-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-61-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-61-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-61-build-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-build-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-64 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 37 to 53
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md`) confirmed
finding **id 24 at HIGH**, report item **H5**. No other id shares the item. The skeptic judged the
finder's fix unsound and corrected it; this unit builds the correction.

`TOOL-dLinkedLibrary-49` bounds each run of `gotchas.py --observe` by the leg's `ceiling` in
`tools/memory-tree/gotchas.py#run_bounded`: a `subprocess.run` with `capture_output=True` and
`timeout`, whose docstring leaves "a grandchild that outlives the kill and holds the pipe" to this unit.
Many manifest legs are `bash` argv that start grandchildren, and `tools/run-gates/regen.py`'s module
docstring says "an MSYS fork can escape Windows parentage and outlive it". At the timeout
`subprocess.run` kills the child alone. On Windows it then reads the pipes to EOF with no bound, so a
grandchild still holding them keeps `--observe` waiting past its bound, the case
`tools/run-gates/regen.py#run_command` measured. On POSIX it returns and leaves the grandchild running.
Unit 49's `hang leg` selftest case sleeps in the child itself, so a child-only kill passes it either way.

This unit rewrites the body of `run_bounded` the way `tools/run-gates/regen.py#run_command` already
runs a bounded command: output to a file, never a pipe, and the whole process tree killed at the bound
by the `run_tree_kill_py` block carried inline. `TOOL-dDeclaredLoop-42` already extracted that block to
`tools/lib/run_tree_kill.py` under its parity row, so this unit adds one carrier and writes no canonical.
It repairs `TOOL-dLinkedLibrary-49` and builds one step after it (order 7).

## 2. Scope (IN)

- **S1** — The canonical block, built by `TOOL-dDeclaredLoop-42` S4; nothing here writes it.
  `tools/lib/run_tree_kill.py#run_tree_kill` sits between `# >>> run_tree_kill_py` and
  `# <<< run_tree_kill_py`, and `tools/run-gates/regen.py` and `tools/loop/loop_witness.py` each carry
  the block inline. Observed by AC2, whose canonical slice is this block.
- **S2** — The observed run. `tools/memory-tree/gotchas.py` carries the `run_tree_kill_py` block inline
  above `run_bounded`, opener to closer byte for byte as the canonical spells it, and imports `signal` at
  module level, the one name the block reads that the module does not import at HEAD. `run_bounded`
  keeps its signature and its contract, and its body is rewritten. It starts `argv` with
  `subprocess.Popen`, `cwd` the scratch clone, stdin `DEVNULL`, stdout to one `tempfile.TemporaryFile()`
  outside the clone, stderr `STDOUT` into it, and `start_new_session=True` on POSIX only, as
  `tools/run-gates/regen.py#run_command` does. It waits with `timeout=ceiling`. On `TimeoutExpired` it calls
  `run_tree_kill` and returns None; otherwise it returns the exit code. It never reads a pipe, and the
  output is discarded, as `capture_output=True` discards it at HEAD. `derive_observe_verdict` and
  `cmd_observe` are unchanged, so a run past the bound still prints `past <n>s`. Observed by AC1.
- **S3** — The parity row, built by `TOOL-dDeclaredLoop-42` S4; nothing here writes it. `PARITY_ROWS` in
  `tools/lib/resolve-python.test.sh` holds the row
  `run_tree_kill_py|$ROOT/$KIT_REL/run_tree_kill.py|$KIT_REL/run_tree_kill`, whose loop finds every
  carrier by its opening marker with `git grep`, so S2's copy joins the row's population with no edit.
  Observed by AC2.

## 3. Non-goals (OUT)

- The verdict table, the bound's value and the status reading: `TOOL-dLinkedLibrary-49` S1 to S3,
  unchanged.
- How the leading `bash` or `python3` of an argv resolves: `TOOL-dLinkedLibrary-67` at order 8, which
  `TOOL-dLinkedLibrary-64` S6 re-observes.
- The canonical, its two existing carriers and the parity row: `TOOL-dDeclaredLoop-42`'s, unchanged.
- Printing a run's output: `run_bounded` discards it, as it does at HEAD.
- Any `KIT_*_VERSION` constant or `gov:kit` marker: the lander mints versions (`tools/push-main.sh`'s
  head comment).

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-49` — `run_bounded`, whose body S2 replaces so the bound holds over the process tree (id 24)
- **hands-off** `TOOL-dLinkedLibrary-67` — S2's observed `Popen` and AC1's `observe-tree-hang` plant, which unit 67 feeds resolved argv and rebuilds (id 2 of the spec audit of units 54 to 64)
- **hands-off** `TOOL-dLinkedLibrary-74` — `run_tree_kill_py`, the observer's output file and AC2, which unit 74 completes (ids 11, 26, 43, 31, 32 of the spec audit of units 54 to 64)

All three edges hold at rev-3. Unit 49 is CLOSED and its §3 hands this unit the grandchild. Unit 67 still
resolves the plant's leading `bash` and the observed argv one step after this unit. Unit 74 still spells
the block `tree_kill_py`, and four of its items now meet code or text that exists. AC2 pipes both
slices through `tr -d '\r'` (its S9). S2 imports `signal` at module level (half of its S10). S2's file
sits outside the clone (half of its S19). The canonical opener already carries the label (its S25).
Unit 74's own revision restates those items; this spec does not edit it.

## 4. Design

### Evidence

- `tools/lib/run_tree_kill.py#run_tree_kill` runs `taskkill /F /T /PID <pid>` on Windows and
  `os.killpg` with `SIGKILL` on POSIX, then kills and reaps the child, each step best-effort. Its module
  docstring says a caller "bounds itself by sending output to a file, never by this kill alone".
- `tools/run-gates/regen.py#run_command` says "OUTPUT THROUGH A FILE, NEVER A PIPE".
  Its comment measured 6.5 s for `sleep 6 & wait` under a 1 s bound when a pipe was read (PINNED, that
  comment). It starts the child into a
  `tempfile.TemporaryFile()` with `start_new_session` on POSIX, and calls `run_tree_kill` on
  `TimeoutExpired`.
- `tools/memory-tree/gotchas.py#derive_observe_verdict` reads None, a run past the bound, as
  `unobservable` with the reason `past <ceiling>s`. `tools/memory-tree/gotchas.py#cmd_observe` prints
  `observed — <class> · <leg> · <verdict>` with the reason indented below it. Under unit 49's F2 it
  records the verdict and never the reason, and an `OSError` from a run becomes its "could not start"
  `Problem`.
- Unit 49's selftest stub leg `hang leg` runs `python hang.py`, which sleeps in the child itself. A
  child-only kill ends it, so that case stays green under HEAD's `run_bounded` and does not stage AC1's
  failing case. The `observe-tree-hang` grandchild case is new.
- `tools/memory-tree/kit.toml` reads `requires = []`, so the memory-tree kit installs without the
  run-gates kit.

### Why a grandchild in the plant

A stub of one sleeping process is killed by a child-only kill, so it cannot tell the two rules apart.
`bash -c '…; python -c "…sleep…"; true'` keeps bash as the parent, because a compound command is not
exec'd in place, and puts python one level down holding the output. Only a tree kill with file-routed
output returns at the bound and leaves no grandchild alive.

### Files touched (estimate)

- `tools/memory-tree/gotchas.py`: S2, and the `observe-tree-hang` selftest case

### Alternatives rejected

- **`subprocess.run(timeout=…, capture_output=True)`, HEAD's body.** On Windows its post-kill read waits
  on a pipe a grandchild holds, the case `tools/run-gates/regen.py#run_command` measured. On POSIX the
  grandchild outlives the return.
- **Importing `run_tree_kill` from `tools/lib/run_tree_kill.py` or `regen.py`.** The lib directory is
  gov-internal and ships nothing (that module's docstring), and the memory-tree kit requires no
  run-gates kit, so the import has no file to find in an adopter.
- **Pipes with `communicate(timeout=…)` after the tree kill.** An escaped MSYS orphan can still hold a
  pipe, which the canonical's docstring rules out.

## 5. Production-readiness checklist

- security — the observed argv runs in a scratch clone, as `TOOL-dLinkedLibrary-24` S3 built it; the
  bound kills the process tree it started and nothing else.
- perf / scale — one temporary file per run in place of two pipes.
- error / empty / loading states — a run that cannot start raises `OSError` from `Popen`, which
  `cmd_observe` turns into its "could not start" `Problem`, as at HEAD.
- observability — a run past its bound prints `past <n>s` beneath its verdict line, as unit 49 built it.
- risks — `taskkill /T` reaches only processes still parented to the child; an orphan that escaped is
  left, and the verb still returns at the bound because no pipe is read. On a Windows node whose bare
  `bash` is WSL's, AC1's grandchild runs in WSL until unit 67 resolves the head.
- testing — the `observe-tree-hang` case of the module's `--selftest`, AC1; the existing parity row,
  AC2.
- migration — none.
- user docs — none under `help/`: `memory/HYGIENE.md`'s `--observe` sentence (unit 49 S4) already names
  the bound.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/gotchas.py --selftest` runs its `observe-tree-hang` case, the
  case calls `cmd_observe` on a class whose `gate:` names a stub leg of `ceiling` 2 (PINNED, the stub's
  row) and whose `planted:` is unit 49's stub patch. The leg's argv is `bash -c 'grep -q BROKEN
  target.txt || exit 0; python -c "<write os.getpid() to <pidfile>, then sleep>"; true'`, with
  `<pidfile>` an absolute path outside the scratch clone, and the grandchild sleeps 10 s (PINNED). The call
  returns within 5 s (PINNED, the case's bound) and prints `unobservable` with `    past 2s` beneath
  it. One second later the pid in `<pidfile>` names no live process, read by `os.kill(pid, 0)` on
  POSIX and a `tasklist` filter on Windows, where `os.kill` would terminate it. The selftest prints `arm ok` before the case's label.
  Red when: `run_bounded` keeps HEAD's body: on Windows the call waits out the grandchild's sleep, and
  on POSIX the grandchild's pid is still live.
- **AC2** — When `git grep -n "^# >>> run_tree_kill_py" -- tools/memory-tree/gotchas.py` runs, it prints
  one line. When `diff` compares the `run_tree_kill_py` slices of `tools/lib/run_tree_kill.py` and
  `tools/memory-tree/gotchas.py`, each cut with
  `awk '/^# >>> run_tree_kill_py/,/^# <<< run_tree_kill_py/'` and piped through `tr -d '\r'`, it prints
  nothing.
  Red when: the copy is absent or drifts from the canonical.

## 7. Gates

`gotchas selftest` · `policy fixtures` · `python resolver (behaviour + inline parity + idiom ban)` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/gotchas.py · covers AC1 · the `observe-tree-hang` selftest case, its failing case staged by HEAD's `run_bounded`, a child-only kill with captured pipes · none

AC2's copy needs no new arm. The existing `run_tree_kill_py` row of the `python resolver` leg grades it
as one more member of its population, and one byte changed in `gotchas.py`'s copy reds that row naming
the file. The leg line is the guards `tools/gate-legs.json` declares for Files touched. `policy fixtures`
names `gotchas.py` by its exact path. `gotchas selftest` is the arm's home, and `python resolver` grades
AC2. The checker's broad guards, a directory carried by many legs, owe nothing.

The new case adds at most 5 s (PINNED, AC1's bound) to the `gotchas selftest` leg, whose manifest
`ceiling` is 300 s (DERIVED: that leg's row in `tools/gate-legs.json`).

What the arm does not check: an MSYS orphan that escapes `taskkill /T`. The case's grandchild is a
native python process that bash starts, so it stays parented, and the arm observes the kill. It does
not observe the escape that file-routed output covers.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 24 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F2 — Where does the kill come from?** Options: (a) the `run_tree_kill_py` block carried inline from
  its canonical `tools/lib/run_tree_kill.py`, graded by the existing parity row; (b) a second
  hand-written kill in `gotchas.py`. At rev-2 the options were to wrap `regen.py`'s kill as a new
  canonical or to extract one under `tools/lib`. `TOOL-dDeclaredLoop-42` S4 has since built the
  extraction, so the wrap is gone and (a) adds one carrier to a canonical that exists. (b) is a copy
  with no gate (the charter's reuse rule). Importing the canonical has no file to find in an adopter,
  §4. RESOLVED (agent, 2026-12-05, delegated): (a), rung 3, the most feature-rich survivor, the seam
  M5 found.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 37 to 53, id 24 (HIGH, item
  H5), on the skeptic's corrected fix.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-67, TOOL-dLinkedLibrary-74, promoted from the spec audit of units 54 to 64; nothing else moved.
- rev-3 · 2026-12-05 · §1 §2 §3 §4 §5 §6 §7 §8 §10 · re-grounded at HEAD under
  2026-12-05-prompt-TOOL-dLinkedLibrary-61-revision-brief. K1: S1 and S3 restated as observations of
  what `TOOL-dDeclaredLoop-42` built, the block renamed `run_tree_kill_py`, AC2 restated against the
  existing row and the canonical in `tools/lib`, Files touched trimmed to `gotchas.py`, §4's
  alternatives and F2 re-read. K2: S2 restated as the body of `run_bounded` rewritten, AC1 restated
  against the verdict text unit 49 prints, and unit 49's `hang leg` case shown not to stage the
  grandchild. K3: every bare line citation re-cited by symbol or quoted line, no version constant
  touched, §7's leg line re-derived from the manifest's guards with the arm's wall-clock against its
  leg's ceiling, and the edges to units 49, 67 and 74 re-read. F1 and F2 carry their fork records.

## 10. Reuse audit

The seam extended is the `run_tree_kill_py` block, canonical in `tools/lib/run_tree_kill.py#run_tree_kill`,
with the file-routed `Popen` of `tools/run-gates/regen.py#run_command` and the `PARITY_ROWS` row that
grades every inline copy. Re-run at rev-3, `python tools/codebase-map/reuse_lookup.py "kill a timed out
child process tree with output routed to a file"` ranked `tree`, `remove_tree`, `read_memory_tree` and
`read_git_output`, each a name-stem match and none a bounded runner. The probe missed the seam, which
was found by reading `regen.py` and the parity table; the stale hit is recorded here as the M5 rule
asks.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding repair a spec-audited unit at the next order step" --terms "spec-audit promoted high finding repairs order inline parity block tree-kill witness before-image"`
