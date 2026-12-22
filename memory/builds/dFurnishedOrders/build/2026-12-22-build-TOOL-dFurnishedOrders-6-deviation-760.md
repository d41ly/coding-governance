# TOOL-dFurnishedOrders-6 deviation 760 — the leg's guard leaves out the roles library

**Serves:** deviation TOOL-dFurnishedOrders-6

- **Departs from:** `TOOL-dFurnishedOrders-6@rev-5` [S9]
- **Hand-off:** spec-to-code
- **Before:** The leg's guard covers what the suite exercises.
- **After:** The guard names the hook, its suite, the spawn guard, the message catalogue, the two hooks-kit readers, the policy kit and the shared library folder, and leaves out `roles_lib.py`, whose reader one arm calls.
- **Cause:** builder discovery
- **Reason:** A guard on the library would trip the guards join for three live specs of other builds that touch it and do not name this leg.
- **Evidence:** `tools/govkit/registry.toml#leg.gov.answered-calls-self-test`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-6
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
