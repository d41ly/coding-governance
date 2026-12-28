# DEPL-dShippedRelease-118 deviation 1022 — the compare reads the ledger's own list too, is one row of a table of such compares, and is asked by a case the bar runs

**Serves:** deviation DEPL-dShippedRelease-118

- **Departs from:** `DEPL-dShippedRelease-118@rev-4` [2]
- **Hand-off:** spec-to-code
- **Before:** S4 names two literals, the enum of the verify schema and the fallback of the ledger, compared by --selftest.
- **After:** read_harness_verdicts reads the ledger's list of the words it takes over as well. check_verdict_set takes the case and reads VERDICT_SETS, which holds the pair of DEPL-dShippedRelease-84 and this one. engine-walk asks both, since no leg runs that self-test.
- **Cause:** builder discovery
- **Reason:** A fifth word let into the ledger alone reaches a report, and a second copy of the compare would be the same function twice.
- **Evidence:** `tools/loop/deploy_items.py#VERDICT_SETS`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-118
- **Made-by:** lease-dShippedRelease
- **Origin:** written
