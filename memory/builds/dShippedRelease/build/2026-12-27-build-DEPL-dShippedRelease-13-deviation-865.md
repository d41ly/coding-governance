# DEPL-dShippedRelease-13 deviation 865 — the criteria's cases share worlds

**Serves:** deviation DEPL-dShippedRelease-13

- **Departs from:** `DEPL-dShippedRelease-13@rev-6` [6, Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** Each of the criteria but AC10 names a case of its own.
- **After:** `core-record` holds AC1 and AC2, `core-routes` holds AC4, AC7, AC8 and AC11, and AC3, AC5, AC6 and AC9 keep the cases named for them. Each check of a shared case opens on its criterion.
- **Cause:** builder discovery
- **Reason:** The brief has criteria that one world answers share it, since a full bar pays for the building of each world.
- **Evidence:** `tools/loop/deploy_fixture.py#CASES`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-13
- **Made-by:** lease-dShippedRelease
- **Origin:** written
