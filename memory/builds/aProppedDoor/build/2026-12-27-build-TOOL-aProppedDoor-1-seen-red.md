# TOOL-aProppedDoor-1 — the gates this build saw red, then green

**Serves:** journal TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6
**Caused-by:** TOOL-aProppedDoor-1

The main loop took these readings on node a, in a throwaway clone at the commits each line names. Each new arm was cut out of its suite, or called by its
own function, and run alone; no suite and no merge bar ran. A staged break stood uncommitted in the clone, the arm read red, and it read green with the break
taken back out.

- The arms of `tools/unattended/unattended.test.sh`, `tools/unattended/check-unattended.test.sh`, `tools/runtime/gate-guard.test.sh` and
  `tools/runtime/stop-guard.test.sh` have no line here: `seen_red.py` resolves none of those files to a leg. Each unit's acceptance ledger holds what its
  builder saw. Those suites run only on the owner's typed `slow suites:` opt-in, which this run does not hold, so no whole run of them is claimed.
- `tools/runlog/selftest.py` was run at `6a55d834` and the four functions that carry this build's arms alone: 34 (PINNED) checks passed with no break.
- The hand observation `TOOL-aProppedDoor-5` AC6 asks for, in a scratch repository whose driver writes a marker file: a commit of `help/` alone left no marker; the commit
  of AC1 left one; a commit of `help/` whose subject names a unit of the build left one; and with the key blank the commit of AC1 left none and printed nothing.

**Evidences:** TOOL-aProppedDoor-1
- seen-red — `run-gates canary` — red `6a55d834` — green `6a55d834` — the build READMEs selecting no item (1t-m), the rows read from the tree (1t-n), and the folder unread (1t-o), one at a time in `tools/run-gates/regen.py`
- seen-red — `build-index selftest` — red `6a55d834` — green `6a55d834` — `add_contract_row` looking for a bound row alone, which binds a README an exempt row names
- seen-red — `runlog selftest` — red `6a55d834` — green `6a55d834` — the notice rule taken out of `tools/runlog/extract.py`, then `OPENING_VERBS` holding the one older verb
- seen-red — `runtime lifecycle fixtures` — red `b1070bd2` — green `b1070bd2` — `read_owner_records` answering every record whatever its place on the ref, read by the case `attend-release`
- seen-red — `loop breakpoint fixtures` — red `6a55d834` — green `6a55d834` — a disposition record releasing a gate the attendance holds, read by the plant `attendance-confirm`
- seen-red — `pre-push self-test` — red `6a55d834` — green `6a55d834` — the hook's block on work without a run cut out, then an exit 1 that names no check 123 taken for a finding
