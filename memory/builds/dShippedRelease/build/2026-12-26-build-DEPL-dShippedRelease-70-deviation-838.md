# DEPL-dShippedRelease-70 deviation 838 — the landing record's own fixture reads the new class, and is not among the files touched

**Serves:** deviation DEPL-dShippedRelease-70

- **Departs from:** `DEPL-dShippedRelease-70@rev-3` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** The files touched are `tools/loop/deploy_items.py` and `help/loop.md` alone.
- **After:** `tools/loop/deploy_fixture.py` moves too: its case `landing-idempotent` expects the class `unlanded` where it expected the containment line, a planted record keeps that line covered, and `landing-takeover` records once more under a later landing.
- **Cause:** builder discovery
- **Reason:** The writer names the class before it asks for containment, so the case of DEPL-dShippedRelease-1 would red at the bar, and S3 asks every read of a landed SHA to run under a later landing.
- **Evidence:** `tools/loop/deploy_fixture.py#check_landing_idempotent`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-70
- **Made-by:** lease-dShippedRelease
- **Origin:** written
