# TOOL-dFurnishedOrders-51 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-51
**Caused-by:** TOOL-dFurnishedOrders-51

No merge bar, no self-test suite and no gate leg was run by this pass. The observations are one probe on node d, 2026-12-23, from base `b3a92ba538`: it cuts the body of the case `interrupt` out of `tools/roles/adopt-roles.test.sh` and runs it by `python -B -c` over the `run_bounded` of `tools/roles/roles_lib.py`. Its stubs and pid files stood in the run's scratch directory rather than under `%TEMP%`, and are removed. The same probe over the body at `c5a6a3a28e` gives the earlier reading. OWED at the close: the gates of the spec's section 7, and the RED-first observation, inside its suite, of the case `interrupt` of arm 75 of `adopt-roles.test.sh` under each break its `New arm:` line stages.

**Evidences:** TOOL-dFurnishedOrders-51
- AC1 — `subprocess.Popen.wait` — with the suite's stub the pid in the file equalled the pid of the process `run_tree_kill` was handed, `poll()` read it running there, the interrupt reached the caller, the child ended and the case passed. S1 to S3 are observed by it, as is their held half at `c5a6a3a28e`.
- AC2 — `run_tree_kill` — replaced by a no-op, the case failed and printed `ended: False`, and the case's own `kill()` ended the child, so S4 and S5 are observed. With the stub that writes a reaped process's pid it failed as `DEAD PROBE: stub pid is not the child's pid`; with the stub that exits while its helper writes, as `DEAD PROBE: stub pid <n> not live before the interrupt`, `<n>` the `Popen` pid. At `c5a6a3a28e` those two printed the same words. A stub that never writes still prints the name of `TOOL-dFurnishedOrders-49` S6.
