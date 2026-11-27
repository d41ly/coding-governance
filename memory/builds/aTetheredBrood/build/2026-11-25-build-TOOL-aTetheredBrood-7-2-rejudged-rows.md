# TOOL-aTetheredBrood-7 — the re-judged process-cleanup rows of aReapedSpinner and aReapedTicket

**Serves:** journal TOOL-aTetheredBrood-7
**Caused-by:** TOOL-aTetheredBrood-7

Each open process-cleanup ask of the two builds, read against the code at this pass's base `15a1b4ce`,
with the rule of the spec's section 4 table that decides its verb. The rows are in
`memory/builds/aTetheredBrood/BACKLOG.md`, in `backlog.py`'s grammar. A verb other than the table's
first is written only on the observation its last column names.

| Ask | Evidence read | Row |
|---|---|---|
| `TOOL-aReapedSpinner-12` | `run-gates.sh#run_leg_reap` still passes `--kill-msys` to `reap.py`, in both its branches, and `run-gates.test.sh` still sets `PROCMON_OK=0` around its reap arms. This build's one `tree-killed` health line is unit 3's own sweep, AC13 of `2026-11-25-build-TOOL-aTetheredBrood-3-1-acceptance-ledger.md`, and not a fixture bar's delegated kill | KEEP |
| `TOOL-aReapedSpinner-13` | `run-gates.sh#ts_try_reap` judges each slot's holder on every tick. The deciding probe, a fixture bar ended by signal 9 while a second waits, runs a bar and is the main loop's at the close: it was not run in this pass; the main loop ran it at the close, `2026-11-26-build-TOOL-aTetheredBrood-10-sig9.py`, and the waiter printed the dead-holder line 504 to 2680 ms after the signal in 5 of 5 runs at a 2 s tick (PINNED) | CLOSED by TOOL-aTetheredBrood-10 |
| `TOOL-aReapedSpinner-14` | the ask is a harness-stopped bar whose parent died. Units 3 and 5 make the bar a declared launcher whose leftovers a watcher ends; `2026-11-25-build-TOOL-aTetheredBrood-1-2-acceptance-ledger.md` records all 33 Windows shapes read ok, `bar-stopped` among them, which passes only when its pool leaves 0 members within the bound | CLOSED by `TOOL-aTetheredBrood-3` |
| `TOOL-aReapedTicket-4` | `ts_try_reap` reads the slot's nonce first and again before its `rm -rf`, and its comment says that narrows the race to an instant and does not close it | KEEP; the ask stays DEFERRED by `TOOL-aMendedFleet-106` |
| the ask `TOOL-aReapedTicket-5`, outside this build's population, so this build files no row for it: a row here would claim an id `aUnblockedFleet` holds (memory hygiene check 13, seen at the close) | the ask is a staleness bound for a run record, which is not a process, and `TOOL-aGraftedHelix-1` advances it | KEEP; the ask stays DEFERRED by `TOOL-aMendedFleet-106` |

Not judged, and given no row, because none is about process cleanup: `TOOL-aReapedSpinner-11`, an
interpreter spelling, and `TOOL-aReapedSpinner-18` and `TOOL-aReapedSpinner-19`, two about stale test
expectations.
