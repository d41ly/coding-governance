# TOOL-aLoweredFloor-9 — acceptance ledger

**Serves:** journal TOOL-aLoweredFloor-9
**Caused-by:** TOOL-aLoweredFloor-9

No merge bar, no self-test suite, no pass leg and no runner ran in this pass, and `py_reads.py
--selftest` was not run either: its plants were called directly by a probe script instead. The
criteria were observed on node a by probe scripts under the session scratchpad, over fixture
repositories made with `git init` under the user temp directory and removed at the end, run once with
the built `py_reads.py` and once with the blob at `18ba23293`. The new arms in
`tools/run-gates/run-gates.evidence.test.sh` are written and `bash -n` clean. Running them, and their
staged reds, is owed to the owner's slow-suite opt-in, which the owner left owed on 2026-12-03.

**Evidences:** TOOL-aLoweredFloor-9
- AC1 — `derive_trace_rows` — the selftest's new plants are written; the selftest itself is owed to
  the close. A probe called the built `derive_trace_rows` with the plant table's inputs over a scratch
  root: a read outside the root and the admitted list read as a `read` gap naming its absolute path, a
  read under an admitted entry and a read of the traced null device with `os.devnull` admitted read as
  no row and no gap, and a read under a git dir inside the root and one under a git dir outside it each
  read as `read · HEAD`. The blob at `18ba23293` carries no such function.
- AC2 — `prove-paths: gap · read · ` — with the reader also opening this worktree's `AGENTS.md` by
  its absolute path, the built verb exited 1 on `prove-paths: UNPROVEN pp` and a `read` gap naming that
  path. At `18ba23293` it printed `prove-paths: PROVEN pp` and exited 0. The control, the reader
  unchanged, printed PROVEN with both.
- AC3 — `prove-paths: gap · read · HEAD` — with the reader spawning `git rev-parse --git-common-dir`
  and opening `HEAD` under what it printed, the built verb printed that one gap line in the fixture and
  in its linked worktree made by `git worktree add`, each exiting 1. At `18ba23293` the fixture
  printed `gap · read · .git/HEAD` and the linked worktree printed PROVEN.
- AC4 — `prove-paths: PROVEN pp` — with the reader opening `GATE_LEGS` when set, the built verb
  printed the same PROVEN line with it unset and with it exported to a file in the scratchpad. At
  `18ba23293` the exported run counted one read fewer than the unset one [DERIVED, from the two printed
  read counts].
- AC5 — `["os.fork"]` — a child interpreter loaded with the built `render_trace_hook()` as its
  `sitecustomize.py` and calling `sys.audit` for both events wrote spawn rows with argv `["os.fork"]`
  and `["os.forkpty"]`, which `derive_trace_rows` and `scan_trace_gaps` graded as the gaps
  `spawn · os.fork` and `spawn · os.forkpty`. The hook at `18ba23293` wrote no spawn row.
- AC6 — `os.fork` — the README greps for `os.fork`, `common git dir` and `GIT_\*` each print at least
  one match; the first moved from none at `HEAD~1`, and the other two already matched there in other
  sections. The diff of `tools/run-gates/run-gates.sh` adds the one `KIT_RUN_GATES_VERSION=1.70` line,
  and the README marker reads `run-gates@1.70`. `check-kit-versions.sh` is a gate and did not run; its
  run is owed to the close.
- AC7 — `FLOOR_ASSERTIONS=389` — the floor rose from 380 by 9 [DERIVED, one per arm R1 to R9], with a
  `RAISED` comment naming TOOL-aLoweredFloor-9.
- AC8 — `prove-paths: UNPROVEN pp` — OWED to the owner's opted-in run: the evidence suite is a slow
  suite. Observed instead: a probe of the built verb over a fixture of its own, planting each arm's change, printed
  each line the arms grep for: the `read · gb/f`, `list · .`, `spawn · git ls-files`,
  `spawn · bash -c true` and `dead path · unused/` gaps, `UNPROVEN pp · the leg exited 1`, and
  `--paths-check` reading `proven`, then `proof stale`, then `no proof row`. The arms' own run is not
  that probe.

## What the close owes

The evidence suite's nine new arms R1 to R9, each observed RED on its staged break as section 7 of the
spec names it and GREEN restored, the module's selftest with its new plants, and the bar. The
fork arm is not exercised end to end on this Windows node; its plant raises the events itself.
