# TOOL-dSteadyBar-4 — the gate profiler reads a leg's tree from its job, and its selftest's four reds are mended

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base e0f261ed · streams tooling · order 4 · closes TOOL-dTrueNorth-101

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-build-TOOL-dSteadyBar-4-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-4-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyBar-4-deviation-5.md](../build/2026-12-23-build-TOOL-dSteadyBar-4-deviation-5.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyBar-4-deviation-6.md](../build/2026-12-23-build-TOOL-dSteadyBar-4-deviation-6.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyBar-4-deviation-7.md](../build/2026-12-23-build-TOOL-dSteadyBar-4-deviation-7.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyBar-4-deviation-8.md](../build/2026-12-23-build-TOOL-dSteadyBar-4-deviation-8.md) | deviation | — |
| [2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md](../build/2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |
| [2026-12-24-prompt-TOOL-dSteadyBar-4-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-4-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-4-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-4-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-4-fold.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-4-fold.md) | research | — |
| [2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md) | diff-review | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |

<!-- /gen:spec-records -->

## 1. Goal

Four arms of the `measure_legs.py` selftest are red on the daily held job. One of them caught a real
defect: the profiler loses a leg's own processes after two `exec`s, so it charges the leg's queued bar
to a stranger. This unit fixes that defect and mends the other three arms, all four of them own code.

## 2. Scope (IN)

**The profiler, in `tools/run-gates/measure_legs.py`:**

- **S1** — `read_job_pids(api, job)` returns the process ids in a leg's Job Object, and
  `scan_leg_trees` adds to each leg's walked tree every such process the census scan also saw.
  Observed by AC1 and AC2.
- **S2** — The foreign census leaves out every process in any leg's tree, so a leg's own bar is not
  counted as foreign gate work beside it. Observed by AC2.

**The arms:**

- **S3** — The turnstile arm's holder keeps the slot until the leg's ticket is in the queue, then
  20 seconds more, in place of 20 seconds from its own start (PINNED, 2026-12-23). Observed by AC2.
- **S4** — The fixture `churn.py` spawns children at a paced rate, each burning a fixed amount of CPU
  time, so the parent's own spawn cost stays small on a fast host. Observed by AC3.
- **S5** — The `AC7 the job veto` arm prints its windows when the veto went unexercised. Observed by AC3.
- **S6** — The `AC11` key arm makes the conversion fail by exporting a failing `cygpath` function,
  because an empty `PATH` does not. Observed by AC4.
- **S7** — The rename arm admits a second safe form, a rename inside a directory the same function made
  with `tempfile.mkdtemp`, and prints every fault it found. Observed by AC5 and AC6.

**The kit's writers, in `tools/run-gates/verdict_flow.py`:**

- **S8** — `write_routing` and `cmd_select` write through one helper, `write_replaced`, whose temp comes
  from `tempfile.mkstemp`. Observed by AC6 and AC7.

**Docs and landing:**

- **S9** — The module docstring and the README's profiler section say a leg's tree is the census walk
  joined with the job's process list. Observed by AC8.
- **S10** — The selftest is green on the daily held job at the default branch's tip, the accept line of
  TOOL-dTrueNorth-101. NOT OBSERVED by this unit: that job runs on the default branch, after the
  owner's landing.

## 3. Non-goals (OUT)

- `tools/process-monitor/`. Its walk has no job to read, and its reaper must not gain members from one.
- The carried block `owned_tempdir_py`. It is safe as written, and its copies sit in many kits.
- The stall thresholds, the census period and the leg's ceiling.
- The moment a ticket sighting is stamped. A wait can read short by about one census tick, and the arm
  leaves room for it.
- The arms the held job printed as `unexercised` because the host has no alias launcher.
- A run of the whole selftest without the owner's typed opt-in.

### Edges

none

## 4. Design

### What is red, and why

The reds come from the held job's log of run 51049694464 at `dcfa9270`. Each was then probed on node d
on 2026-12-23 from a scratch driver: `AC15` and `AC7` by calling the arm's function, `AC11` and `AC6`
by calling the functions the arm grades. The first reading of the log classed `AC7` and `AC15` as
candidates for the runner's environment. `AC15` is red on node d too, and `AC7` turns on the fixture.

| Arm | Cause | Class | On node d |
|---|---|---|---|
| `AC15 the leg's own bar waited` | the leg's tree loses a process after two `exec`s | own, product code | red, same reading |
| `AC11 a key that does not convert` | Git's `bin/bash.exe` puts its own `/usr/bin` ahead of the `PATH` it is given, so `cygpath` still runs | own, the arm | red, same reading |
| `AC6 every rename under the kit` | the arm does not know the private-directory form, and two writers use a fixed temp name | own, both | red, same reading |
| `AC7 the job veto` | the fixture's parent spends too much CPU of its own on spawning | own, the fixture; its rate rides on host speed | green, 242 processes against the runner's 914 |

**AC15.** `queued.sh` ends in `exec bash … run-gates.sh`, and the leg's root has already run one
`exec`. The second `exec` leaves the new process with a Windows parent that has exited and an MSYS
parent of 1. `tools/process-monitor/reap.py#build_walk` follows parents, so it cannot reach it. A
two-script probe showed the same under both of Git's bash binaries. In the arm's own run the ticket's
census cell read `foreign` at every tick. The process was in the leg's Job Object each time it was
asked, because a job keeps every descendant.

**AC7.** The runner's log prints no window values, so its cause is inferred: UNVERIFIED on the runner.
The arm wants a window whose tree delta is under 0.5 seconds. The parent's own CPU is part of that
delta and grows with the number of spawns, and the runner spawned nearly four times as many as node d.
S4 removes the dependence, and S5 makes a further red carry its own evidence.

**AC6.** The arm cuts its message at 600 characters, which hid two of the six faults in this kit:
`write_routing` and `cmd_select` in `verdict_flow.py`. Both write a fixed `.tmp` name beside the
destination, which is the class TOOL-dRedressedBar-21 closed elsewhere. The other four are copies of
one carried block, `init_owned_tempdir`.

### The job's process list

`read_job_pids(api, job)` calls `QueryInformationJobObject` with class 3,
`JobObjectBasicProcessIdList`. The buffer starts at 256 ids. On `ERROR_MORE_DATA` (234) it grows to the
assigned count plus 64 and asks again. Any other failure raises `OSError`, as
`tools/run-gates/measure_legs.py#read_job_accounting` does.

`derive_tick_readings` reads the list once per overlapping leg that has a job, just before it calls
`scan_leg_trees(pm, rows, roots, members)`. `members` maps a leg index to that set of ids. The tree is
the walk, then the listed ids that pass two tests, in ascending order:

1. The id has a row in this scan.
2. Its row is not older than the root's row, when the root has one. A recycled id cannot be a child of
   a process it predates, which is the rule `tools/process-monitor/scope.py#build_edges` applies.

The walk stays, because a process an alias launcher starts leaves the job. When the list cannot be
read, the tree is the walk alone, and the run prints
`measure-legs: JOB LIST UNREAD  <leg>  (<error>)` once for that leg.

`own`, the set `measure_foreign` leaves out, gains the ids of every tree of that tick.

A prototype of the joined tree, patched in memory over the kit at BASE, charged the ticket to the leg and
turned the arm green. The change to `own` was not prototyped, and AC2 is its first observation.

### The holder

The holder's command becomes `<bash> -c <script>`, with `<bash>` the one `resolve_bash` found. The
script is one line, held in the constant `HOLD_UNTIL_TICKET`. It polls the queue directory under the
turnstile key every half second, for at most 120 seconds (PINNED, that constant, 2026-12-23). At the
first ticket it sleeps 20 seconds (PINNED, that constant, 2026-12-23) and exits. The arm's `HOME` is its
own, so any ticket there is the leg's. A ticket that never comes ends the holder by itself, and the arm
fails on its reading.

Twenty seconds is a declared bound. A probe with 8 seconds (PINNED, node d, 2026-12-23) read a wait of
1.6 seconds, because one census tick took 7 seconds (PINNED, node d, 2026-12-23) on a busy host and a
wait ends at its last sighting. Two probes with 20 seconds (PINNED, node d, 2026-12-23) read 18.7 and
19.6 against the arm's floor of 5.

### The churn fixture

Each child runs until its own `time.process_time()` reaches 0.1 seconds. The parent waits for it, then
sleeps 0.15 seconds. The spawn count now follows the clock and not the host's speed. A probe read tree
deltas of 0.031 and 0.078 seconds against job deltas of 2.375 and 1.703, with no stall (PINNED, node d,
2026-12-23).

### The key arm

The arm passes the environment `dict(os.environ, **{"BASH_FUNC_cygpath%%": "() {  return 1; }"})`. Bash
imports an exported function ahead of any `PATH` lookup, so the conversion fails under either bash. A
second case exports a function that prints its argument unchanged, so the conversion answers with no
drive letter. Both must read `("", "")` and be refused. A probe read that under both binaries.

### The rename rule

`read_rename_faults(call, fn)` returns the reasons one rename breaks the rule, and none for a safe one.
It holds the two reasons the arm has today. It returns none when `check_private_rename(call, fn)` is
true, which needs all of these:

- The temp is a name bound to `os.path.join(<d>, …)`, and `<d>` is a name bound to
  `tempfile.mkdtemp(…)` in the same function.
- The destination is written `os.path.join(<d>, …)` over the same `<d>`.
- Every `open` or `os.open` in the function opens that temp name.
- The function binds the temp name and `<d>` exactly once each, and neither is a parameter of it.
- Each part joined onto `<d>` opens with literal text and spells no separator, drive or parent step.

Such a directory has an unpredictable name and is its owner's alone, so nobody can plant a link at a
name inside it. That is the property the `mkstemp` form buys, reached another way. Without the last two
conditions, a join with a parent step or a rebound directory name would leave the made directory and
still pass.

The arm then grades a small table of planted sources as well as the kit. One is safe and admitted. Six
are refused:

- a fixed name beside the destination;
- a temp outside the made directory;
- a destination outside it;
- a second `open`;
- a join that climbs out of the made directory;
- a made directory's name bound again.

A prototype of the first three conditions refused the first four and admitted the four carried copies.
The message opens with the fault count and is not cut.

### The two writers

`write_replaced(path, data)` in `verdict_flow.py` makes its temp with `tempfile.mkstemp` in the
destination's folder, writes the bytes, renames it, and on any exception removes the temp and raises
again. The temp is created owner-only, so `write_routing` drops its `chmod`. The selection record
becomes owner-only too, which its readers, all run by the same user, do not notice.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `read_job_pids` | function, `measure_legs.py` | `py.function` (`--suggest`: OK) |
| `check_private_rename` | function, `measure_legs.py` | `py.function` (`--suggest`: OK) |
| `read_rename_faults` | function, `measure_legs.py` | `py.function` (`--suggest`: OK) |
| `test_leg_trees` | selftest arm, `measure_legs.py` | `py.function`, the shape of its siblings |
| `write_replaced` | function, `verdict_flow.py` | `py.function`, the name `attr_cache.py` already uses |
| `JOB_BASIC_PROCESS_ID_LIST`, `HOLD_UNTIL_TICKET` | constants, `measure_legs.py` | none declared |

Each new function carries a docstring whose first sentence is its purpose.

### What it does not check

- A process that enters and leaves the job between two scans. It is still counted in `unseen`.
- An id recycled into the job between the scan and the list read, when its old row is younger than the
  root. One tick could then charge a stranger's row to the leg.
- A rename whose temp is built in a way the static rule cannot read. It is refused, not admitted.
- A writer that uses a fixed temp name and never renames.

### Files touched (estimate)

- `tools/run-gates/measure_legs.py`
- `tools/run-gates/verdict_flow.py`
- `tools/run-gates/fixtures/measure-legs/churn.py`
- `tools/run-gates/README.md`
- `help/measure-legs.md`, the profiler's user page
- `memory/map/generated/symbols.json`, generated, which lists the new functions

### Alternatives rejected

- **Take the `exec` out of `queued.sh`.** The arm would pass and the profiler would still misread every
  real leg that does the same.
- **Class AC7 and AC15 as environment.** AC15 is red on node d too, and AC7 has a fix that does not
  depend on the host.
- **Exempt `init_owned_tempdir` by name in the rename arm.** A name says nothing about safety, and a
  later edit of the block would stay unread.
- **Rewrite the carried block to use `mkstemp`.** It would touch every kit that carries the block, for a
  file already inside a private directory.
- **Import `held_halves.write_replace` into `verdict_flow.py`.** The hook suite's fixtures copy
  `verdict_flow.py` with only `leg_factory.py` and `regen.py` (`.githooks/pre-push.test.sh`), so the
  import would break them. Moving the writer into `leg_factory.py` breaks the fixtures that copy
  `held_halves.py` without it.
- **Give `cygpath` a missing `PATH` through Git's inner bash.** It ties the arm to one install's layout.

## 5. Production-readiness checklist

- security — two fixed temp names go, and both records are created owner-only. The rename rule widens
  by one form, and six planted sources hold it.
- perf / scale — one extra kernel call per leg per census tick, and no spawn. The turnstile arm runs
  about ten seconds longer than at BASE, well inside the leg's ceiling.
- error / empty / loading states — an unreadable job list falls back to the walk and says so once.
- observability — the veto arm prints its windows, and the rename arm prints every fault.
- risks — a leg's tree grows, so its stall windows see more CPU. That can only end a false STALLED.
- testing — the arms in section 7, each probed alone.
- migration — none. The record's fields keep their names; `ts_queued`, `ts_wait_s` and `foreign` read
  truer.
- user docs — the profiler section of `tools/run-gates/README.md`, and `help/measure-legs.md`, the
  profiler's user page. That page says how a leg's processes are found and what the printed
  `JOB LIST UNREAD` line means.

## 6. Acceptance criteria

Each probe is a driver in the run's scratch folder. It puts `tools/run-gates` on `sys.path`, imports
`measure_legs`, points `TMPDIR`, `TEMP` and `TMP` at a fresh folder there, and calls one function. No
probe calls `cmd_selftest`.

- **AC1** — When a driver starts a leg with `run_leg` whose script `exec`s a second script that sleeps,
  the sleeping script's process is in what `scan_leg_trees` returns for that leg. When
  `test_leg_trees` runs over planted rows, a listed id with no row and one older than the root are both
  left out.
  Red when: the tree is the parent walk alone, or a listed id is added without the two tests.
- **AC2** — When a driver calls `test_turnstile_run`, its five checks print `ok`. The fifth reads the
  run's `census.tsv`: at the ticks that show the leg's ticket, the `roots` cell names no process of the
  leg. In that file the ticket cell ends in the leg's index and never `foreign`.
  Red when: the job list is dropped, where the wait reads `0.0`, or the trees are left out of `own`,
  where the fifth check fails and the other four pass.
  cost: about 45 seconds (PINNED, 2026-12-23).
- **AC3** — When a driver calls `test_stall_run`, `AC7 the job veto` prints `ok`, and at least one
  window of the churn leg reads a tree delta under 0.5 and a job delta over 0.5. With the churn leg
  replaced by `steady.py`, the arm fails and its message holds `tree_delta`.
  Red when: the unexercised message names no window, or the churn parent's CPU carries the delta.
  cost: about 60 seconds a run (PINNED, 2026-12-23).
- **AC4** — When a driver calls `test_turnstile_key`, every check prints `ok` with
  `profile_bar.resolve_bash` answering the bash launcher under Git's own `bin` folder.
  Red when: the arm empties `PATH` instead, or `resolve_turnstile_dir` keeps a spelling it could not
  convert.
- **AC5** — When a driver calls `read_rename_faults` over the six planted sources section 4 lists as
  refused, each returns at least one fault, and over `init_owned_tempdir` it returns none.
  Red when: the private form admits a temp or a destination outside the made directory.
- **AC6** — When a driver calls `test_write_atomic_temp`, every check prints `ok`. With one
  `os.replace` of `verdict_flow.py` put back on a fixed name in a scratch copy of the kit, the rename
  check fails and names that function.
  Red when: a fixed-name writer passes, or the message is cut before it.
- **AC7** — When a driver calls `write_routing` and `cmd_select` in a scratch repository, each writes
  the bytes it wrote at BASE and leaves no `.tmp` file, and a hard link planted at the old fixed temp
  name keeps its bytes.
  Red when: either writer opens a fixed name.
- **AC8** — When `grep -c "process list" tools/run-gates/README.md tools/run-gates/measure_legs.py`
  runs, both counts are at least 1, and `test_signal_docs` still prints `ok`.
  Red when: either text says the tree is walked from the root alone.

## 7. Gates

`measure-legs selftest` · `process-monitor census selftest` · `profile-bar selftest` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/measure_legs.py --selftest · covers AC1 · `test_leg_trees`, planted rows and a planted id list; staged by returning the walk alone · none
New arm: tools/run-gates/measure_legs.py --selftest · covers AC2 · `test_turnstile_run` with the ticket-bound holder; staged by an empty `members` map · none
New arm: tools/run-gates/measure_legs.py --selftest · covers AC3 · `test_stall_run` over the paced churn; staged by naming `steady.py` in the churn row · none
New arm: tools/run-gates/measure_legs.py --selftest · covers AC4 · `test_turnstile_key` with the exported function; staged by restoring a bash-spelling fallback · none
New arm: tools/run-gates/measure_legs.py --selftest · covers AC5 AC6 · `test_write_atomic_temp` with the planted table; staged by a fixed temp name in `write_routing` · none

The selftest is slow and held, so its run stays owed until the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the build's brief, item 4, the held job's log and the probes
  section 4 names.
- rev-2 · 2026-12-24 · §4 · §5 · §6 AC2 AC5 · §7 · under the fold record
  `2026-12-24-prompt-TOOL-dSteadyBar-4-fold`, folds
  `2026-12-23-build-TOOL-dSteadyBar-4-deviation-5` (additive): the profiler's help page is touched, in §5 and in
  Files touched; `2026-12-23-build-TOOL-dSteadyBar-4-deviation-6` (additive): AC2's arm has a fifth check, on the
  `roots` cell; `2026-12-23-build-TOOL-dSteadyBar-4-deviation-7` (stricter): the private rename form needs names bound
  once and plain joined parts, and two more planted sources hold it, which §5 and AC5 count; and
  `2026-12-23-build-TOOL-dSteadyBar-4-deviation-8` (additive): Files touched gains the generated symbol list,
  and §7 the two legs that path trips. The figures the pinned-facts arm named, in §2, §4, §6 and §10, carry PINNED
  on their lines, and none changes. No criterion's label or number moves.

## 10. Reuse audit

The seams extended are `scan_leg_trees` and `read_job_accounting` in `tools/run-gates/measure_legs.py`,
which already hold each leg's job handle, and the static rename arm of TOOL-dRedressedBar-21. The
temp-file writer follows `tools/run-gates/held_halves.py#write_replace`, and section 4 says why it
cannot be imported. No reuse scout record exists for this build at the time of writing, and for the job
list no existing seam fits: no file under `tools/` reads `JobObjectBasicProcessIdList`.

`gotchas.py --for-paths` over the four files selects `subprocess-resolves-a-different-shell`, which is
the AC11 cause, and `fixture-passes-by-finding-nothing`, which the planted cases and staged breaks
answer. The recall query timed out on node d after 100 seconds (PINNED, 2026-12-23), so its hits are not
recorded.

Recall terms used: measure_legs turnstile ticket holder scan_leg_trees build_walk job-object exec msys_ppid ts_wait_s
