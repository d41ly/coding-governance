# DEPL-dShippedRelease-93 deviation 852 — the brief's three findings ride this unit: a lost remote's class, the lander suite's budget and the deploy items ceiling

**Serves:** deviation DEPL-dShippedRelease-93

- **Departs from:** `DEPL-dShippedRelease-93@rev-3` [2, Scope]
- **Hand-off:** spec-to-code
- **Before:** Section 2 holds the verb, the write and the scope of the landed exit, and names no other landing class and no cost row.
- **After:** The attended landing sets `LAND_LOST` where its push found the remote unreachable, so its record reads `unreachable`; the plant `class-attended-lost` and a row of the lander's suite observe it. The suite's budget row prices the rows added since it was last set, and the `deploy items` leg's ceiling is raised for the three new cases.
- **Cause:** builder discovery
- **Reason:** The unit's build brief hands it DEPL-dShippedRelease-151 and two cost rows, since they sit in the files this unit edits. Run without the repair, the plant's record reads refused, so the ask is real.
- **Evidence:** `tools/loop/deploy_items.py#check_attended_lost`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-93
- **Made-by:** lease-dShippedRelease
- **Origin:** written
