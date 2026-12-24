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

**The fix pass over round 1 of the closing review**, 2026-12-23, node a, by the same rules. Every red below is one run of
the plant `one-build` over one scratch copy of `tools/` holding all five breaks, each red on its own row; the worktree
gave the green on every row.

- seen-red — `runtime selftest` — red `281f3e208f` — green `281f3e208f` — M5, the value test weakened to `^[^-]`: `../x`, `a/b`, `.x` and `a b` admitted, AC4's refusal row red
- seen-red — `runtime selftest` — red `281f3e208f` — green `281f3e208f` — L4, `seen=1` taken off the unread-tag path: two lines in place of one, AC4's fleet-tag row red
- seen-red — `runtime selftest` — red `281f3e208f` — green `281f3e208f` — M4, `run_tick` as it stood: `RESUME_ATTEMPTS="six"` printed no reason, AC5's other-prefix row red
- seen-red — `runtime selftest` — red `281f3e208f` — green `281f3e208f` — L2, `run_tick` as it stood, over a pipe: a 15 s bound came back after 91.3 s (PINNED 2026-12-23) saying `not run`, AC5's bound row red
- seen-red — `runtime selftest` — red `281f3e208f` — green `281f3e208f` — the epoch not taken from the one lease row: `the lease's epoch is unread`, AC1's start row red

- L1 and L2 — the paragraph of `help/runtime.md` on reading a start's lines is rewritten once, as one rule over all of them.
  The check L1 proposes, a parser of the outcome words the tick can print, is not built: the fix pass's handoff rules it
  out. So nothing checks that a new outcome word is placed by that paragraph.
- One lease read fewer — confirmed in `run_beat` of `tools/runtime/supervise.py`: a lease whose epoch is past the
  supervisor's own goes to `run_fence`, which ends its acts and the supervisor. A driver that logged its calls saw one
  read, `--lease status build fx`, under `--build fx`, and `--claims` and then one status read a lease with no
  `--build`. A read that failed printed `not checked` and started nothing. AC7's count of four lease reads a start
  predates this. The departure from the spec is deviation 2.
- AC7, timed again by the driver after both fix passes — four dry runs at full machine load took
  71, 69, 64 and 61 s (PINNED 2026-12-23), so its bound of 60 s (PINNED 2026-12-23) is MISSED at this load. Each printed the one
  line about dFurnishedOrders and started nothing. A trace puts 49 s of the 61 (PINNED 2026-12-23) in the driver's one lease
  read, dozens of process starts, while a bare `git rev-parse` took 859 ms (PINNED 2026-12-23) here. TOOL-aNarrowedTick-3 carries the rest.
- Existing cases whose path changed, run again and green: `whole-tick`, `start`, `spike-failed`, `follow`, `two-drivers`
  and `hosted-act` of `run.py`, and `stopped-tick` and `stopped-dry` of `owner_fixture.py`. The real driver answered the one
  read in two scratch worlds: with no lease the tick printed the no-lease line, and with a live one `would start (dry-run)`.

**Owed.** The suite `tools/runtime/resume-tick.test.sh` and the legs `runtime selftest` and `runtime owner fixtures` did
not run.
