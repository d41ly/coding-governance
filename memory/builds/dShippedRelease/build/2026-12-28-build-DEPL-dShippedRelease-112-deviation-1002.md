# DEPL-dShippedRelease-112 deviation 1002 — the legs that run the unit's arms are deploy items and review-replay selftest, which section 7 does not list

**Serves:** deviation DEPL-dShippedRelease-112

- **Departs from:** `DEPL-dShippedRelease-112@rev-5` [7]
- **Hand-off:** spec-to-code
- **Before:** Section 7 lists eight legs and an arm in each of tools/loop/deploy_fixture.py and tools/workflows/review_replay.py.
- **After:** The first arm runs in the leg deploy items and the second in the leg review-replay selftest. No leg was added or changed.
- **Cause:** builder discovery
- **Reason:** The close reads its owed legs off this section, and none of those it lists runs either file's checks.
- **Evidence:** `tools/gate-legs.json#leg.gov.deploy-items`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-112
- **Made-by:** lease-dShippedRelease
- **Origin:** written
