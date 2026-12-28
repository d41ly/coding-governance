# DEPL-dShippedRelease-111 deviation 1000 — the leg that runs the unit's cases is deploy items, which section 7 does not list

**Serves:** deviation DEPL-dShippedRelease-111

- **Departs from:** `DEPL-dShippedRelease-111@rev-3` [7]
- **Hand-off:** spec-to-code
- **Before:** Section 7 lists the spec tokens and the memory hygiene legs, and an arm in tools/loop/deploy_fixture.py.
- **After:** The arm runs in the leg deploy items, which runs every case of that file. No leg was added or changed.
- **Cause:** builder discovery
- **Reason:** The close reads its owed legs off this section, and neither listed leg runs a case of the fixture.
- **Evidence:** `tools/gate-legs.json#leg.gov.deploy-items`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-111
- **Made-by:** lease-dShippedRelease
- **Origin:** written
