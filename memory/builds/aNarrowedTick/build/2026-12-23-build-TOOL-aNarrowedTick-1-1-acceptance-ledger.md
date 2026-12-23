# TOOL-aNarrowedTick-1 — acceptance ledger

**Serves:** log TOOL-aNarrowedTick-1
**Made-by:** owner
**Caused-by:** TOOL-aNarrowedTick-1
**Origin:** written

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon's one-name check. Every observation is
the builder's direct plant run on 2026-12-23, node a, each over a scratch install the fixture made and removed. Neither
the tick nor `run.py` ran against this repository, dry run included.

**Evidences:** TOOL-aNarrowedTick-1
- AC1 — `one-build` — `run.py fx` over the leases of `fx` and `gx` printed `supervisor — fx · started`, left no file that
  opens `gx.`, named `gx` nowhere and answered inside 60 seconds (PINNED 2026-12-23).
- AC2 — `--build fx` — with `--dry-run` and without, every line on standard output opened `supervisor — fx ·`; the dry
  run said `would start` and left no file that opens `fx.`.
- AC3 — `whole-tick` — one ordinary tick started the supervisors of `fx` and `gx` and printed a `cadence —` line.
- AC4 — `--build` — the empty value, the missing value and `--build --dry-run` each exited 2, named `--build` on standard
  error and printed nothing on standard output. The slug `hx`, which no lease names, exited 0 with the one line of
  section 4, and neither build had a file.
- AC5 — `resume-tick: REFUSED` — `run.py fx` printed it once the install's `.unattended.conf` was gone.
- AC6 — `grep -c -e "--build <slug>"` — 8 in `help/runtime.md`, 1 in `tools/runtime/README.md`, 3 in
  `tools/runtime/resume-tick.sh` and 2 in `tools/runtime/run.py` (PINNED 2026-12-23); the search for the old sentence
  printed nothing.
- AC7 — `--dry-run --build` — the driver's run on this node, which holds a live lease of dFurnishedOrders: the one line
  `supervisor — dFurnishedOrders · would start (dry-run)`, exit 0, nothing started. It took
  59, 30, 44 and 45 seconds (PINNED 2026-12-23) with the machine at full load, most of it the driver's one read of the leases. A whole start reads
  them four times, and no real start ran, so its time on this node is not shown to stay under a minute.
- seen-red — `runtime selftest` — red `81f4a60f45` — green `81f4a60f45` — `run_tick` without `--build`: the plant `one-build` red on AC1, four `gx.` files beside `fx`
- seen-red — `runtime selftest` — red `81f4a60f45` — green `81f4a60f45` — the early exit taken out: `one-build` red on both AC2 rows and on the one-line row of AC4
- seen-red — `runtime selftest` — red `81f4a60f45` — green `81f4a60f45` — the value test replaced by a count of words: `one-build` red on AC4, the empty value starting both builds
- seen-red — `runtime selftest` — red `81f4a60f45` — green `81f4a60f45` — the line after the loop taken out: `one-build` red on the one-line row of AC4
- seen-red — `runtime selftest` — red `81f4a60f45` — green `81f4a60f45` — the old line filter of `run_build`: `one-build` red on AC5
- seen-red — `runtime selftest` — red `81f4a60f45` — green `81f4a60f45` — the row skip made unconditional: `whole-tick` red on AC3, neither build started

Both SHAs of each line are the commit the uncommitted change stood on. Each break was staged in a copy of `tools/` under
the scratchpad, and the unbroken worktree gave the green. The leg itself did not run.

**Owed.** The suite `tools/runtime/resume-tick.test.sh` and the leg `runtime selftest` did not run.
