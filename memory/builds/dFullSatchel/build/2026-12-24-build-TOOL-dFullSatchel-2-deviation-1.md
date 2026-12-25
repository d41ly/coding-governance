# TOOL-dFullSatchel-2 deviation 1 — a reader importing one module is graded as a population of one, not zero

**Serves:** deviation TOOL-dFullSatchel-2

- **Departs from:** `TOOL-dFullSatchel-2@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Fewer than two modules answers a population of 0 with one finding, which run_arm prints as a finding under either empty
- **After:** Fewer than two modules answers a population of 1, the reader itself, with the one finding naming it and the count
- **Cause:** builder discovery
- **Reason:** run_arm adds its own population finding to every 0 that carries a finding, so a population of 0 printed two findings and AC4 asks for one
- **Evidence:** tools/policy/check_policy.py#run_arm
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFullSatchel under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFullSatchel-2
- **Made-by:** owner
- **Origin:** written
