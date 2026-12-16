# TOOL-aNamedWedge-2 — acceptance ledger

**Serves:** journal TOOL-aNamedWedge-2
**Caused-by:** TOOL-aNamedWedge-2

Observed by the main session at `7a90e5441`. `ARM` is the spec's single-arm command; it runs the four
cases of `test_a_hung_shell_read_names_its_msys_pid`, each with its own assertion, and the arm's red on
BASE's `owner.py` was observed by the unit's builder.

**Evidences:** TOOL-aNamedWedge-2
- AC1 — `ARM` printed `ok   test_a_hung_shell_read_names_its_msys_pid` and exited 0; its environ-wedged case asserts the refusal names row 2's logged pid as wedged.
- AC2 — the same `ARM` run passed its environ-slow case, which asserts `which is not wedged`.
- AC3 — the same `ARM` run passed its status-wedged case, which asserts row 2's pid is named wedged.
- AC4 — the same `ARM` run passed its before-row case, which asserts `did not answer within 3s` and no `msys pid`.
- AC5 — the extracted-function probe with `STUB=sleep` printed `<epoch>^Iunknown^I$`, `rc=0 took=10s`, and `census.ps` at 0 bytes. (DERIVED)
- AC6 — the extracted-function probe with `STUB=real` printed `<epoch>^I0^I$`, a number in the second field, `rc=0 took=1s`.
- AC7 — `grep -n "wedged" help/process-cleanup.md` printed line 101, the BLIND row's sentence, and `grep -n "census.ps" tools/run-gates/README.md` printed line 1038.
- AC8 — the `process-monitor census selftest` row reads 65, and its note names `test_a_hung_shell_read_names_its_msys_pid`, this unit's arm.

## Owed to the close

The process-monitor census selftest and `run-gates.evidence.test.sh` at `FLOOR_ASSERTIONS` 403, held without the owner's `slow suites:`.
