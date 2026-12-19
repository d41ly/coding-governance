# TOOL-dEarlyRed-10 — acceptance ledger

**Serves:** log TOOL-dEarlyRed-10
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-10

No merge bar, self-test suite or gate leg ran in this pass. Every observation below is the builder's pass-time
probe on 2026-12-14 from base `7bd0a9afd`: AC1 and AC2 in a git fixture under `%TEMP%/er10`, built as the
suite builds its grant fixture with the run-gates kit's runner planted after the first commit, and removed
after; `S` a scratch tree under the run's scratchpad holding copies of `tools/gate-legs.json` and of
`gate-guard.js`, `run-lease.js` and `stop-guard.js`, the copy's `h.what === 'suite'` filter removed. The
`New arm:` line of §6 is owed its RED-first observation at the close.

**Evidences:** TOOL-dEarlyRed-10
- AC1 — `.git/suite-grants` — `H` against the shipped `node tools/unattended/gate-guard.js` exited 0 with empty stderr, and the fixture's `.git/suite-grants` did not exist.
- AC2 — `s1.tsv` — first, in the fixture without the plant, the shape at `4fb28718`, `S`'s copy exited 0 and wrote nothing; then, with the plant, the same copy exited 0, printed `gate-guard: granted run-selftests.sh to session s1 — kit tools/run-gates touched`, and `s1.tsv` held `<epoch>\ts1\trun-selftests.sh`.
- AC3 — `GR_BASE=` — the grep printed `GR_BASE=` at line 912, the line writing the planted runner at 919, and `commit -q -am two` at 921.
- AC4 — `memory/project/shell-role.txt` — the measure mode printed 707 at this pass against the row's 699; the row is left for the main loop to widen after units 8 and 10 land, deviation 17, and no spawn-idiom row of the suite moved. DERIVED
- AC5 — `FLOOR_ASSERTIONS=` — the grep printed 239 at this pass and 238 at `4fb28718`, with a `RAISED` comment line naming `TOOL-dEarlyRed-10` beneath it. DERIVED

## At the close

- AC4 — `memory/project/shell-role.txt` — the row was set to its measured 707 at `013532a09`, through `ratchet.py widen` (widen-10).
- GR4's RED-first observation stays owed: the owner ruled "Land with them owed" (relayed by dFreeFlow, 2026-12-15), and the wrap-up names it.
