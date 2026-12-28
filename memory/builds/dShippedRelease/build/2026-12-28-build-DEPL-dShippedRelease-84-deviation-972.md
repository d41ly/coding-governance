# DEPL-dShippedRelease-84 deviation 972 — a leg runs the compare of the two verdict sets

**Serves:** deviation DEPL-dShippedRelease-84

- **Departs from:** `DEPL-dShippedRelease-84@rev-4` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** The compare runs under deploy_items.py --selftest alone.
- **After:** check_verdict_set is a case of --selftest, by the plant verdicts-one-set, and check_verdict_reads of deploy_fixture.py asks it too, over this tree and over scratch copies of the hygiene script that respell a verdict, add one and hold none. The deploy items leg runs that on every bar.
- **Cause:** builder discovery
- **Reason:** No leg of the gate runs deploy_items.py --selftest, so a set that drifted would have been seen by nobody.
- **Evidence:** `tools/loop/deploy_fixture.py#check_verdict_reads`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-84
- **Made-by:** lease-dShippedRelease
- **Origin:** written
