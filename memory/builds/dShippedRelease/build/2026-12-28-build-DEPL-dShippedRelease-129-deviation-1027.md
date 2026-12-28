# DEPL-dShippedRelease-129 deviation 1027 — the case is another name of the late close case, and its two closes are asked in the process of that case

**Serves:** deviation DEPL-dShippedRelease-129

- **Departs from:** `DEPL-dShippedRelease-129@rev-3` [6]
- **Hand-off:** spec-to-code
- **Before:** AC1 and AC3 read the exit and the line of the driver verb deploy close, under a case called engine-handover-no-release.
- **After:** CASE_NAMES maps engine-handover-no-release to engine-two-runs-late-close. Both plants are read by the close verb of deploy_items.py in the process of the case, which is the program the driver runs. The driver itself is asked once in that world over a forged field, by the check of DEPL-dShippedRelease-123 AC2.
- **Cause:** builder discovery
- **Reason:** The leg pays for every walk through the driver, and the file states the rule that an item the driver passes whole is asked through it once in a case.
- **Evidence:** `tools/loop/deploy_fixture.py#CASE_NAMES`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-129
- **Made-by:** lease-dShippedRelease
- **Origin:** written
