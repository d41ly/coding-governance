# DEPL-dShippedRelease-58 deviation 893 — the new cases are names of landed cases, and the order is read from the guide

**Serves:** deviation DEPL-dShippedRelease-58

- **Departs from:** `DEPL-dShippedRelease-58@rev-4` [6, AC1, AC2, AC4 and AC5]
- **Hand-off:** spec-to-code
- **Before:** `engine-to-land`, `engine-land-order` and `engine-recommend-rewalk` are cases of their own, the second following the whole documented order.
- **After:** Each is a name in `CASE_NAMES` over a landed case's world, and `engine-wired` holds AC4. `engine-land-order` reads the order from the verbs guide, compares it, and lands by the command the guide names there; the walks, the close and `--landed` run in the worlds that already held them. AC1's walk starts after `item.deploy.mandate`.
- **Cause:** builder discovery
- **Reason:** Every full bar pays for each world and each walk through the driver, and the brief asks for no new world where a landed one serves.
- **Evidence:** `tools/loop/deploy_fixture.py#read_documented_order`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-58
- **Made-by:** lease-dShippedRelease
- **Origin:** written
