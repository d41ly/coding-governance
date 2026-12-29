# DEPL-dShippedRelease-98 deviation 1140 — the check reads a fourth end, and its arm breaks each of the three

**Serves:** deviation DEPL-dShippedRelease-98

- **Departs from:** `DEPL-dShippedRelease-98@rev-3` [2 S2, 6 AC2, 7]
- **Hand-off:** spec-to-code
- **Before:** The check drives the predicate, the strip and the block, and AC2 cuts the block's clause alone, naming ssh://u:tok@example.invalid/g.
- **After:** It also reads the shipped receipt check over each address and over what was recorded of it. The arm changes one rule at the block, one at the predicate and one at the strip, and each names the one row it breaks. A row is named as the table spells it, its secret and its host as holes.
- **Cause:** builder discovery
- **Reason:** The build brief asks for a disagreement seen at each reader, and the row the block's cut breaks holds the shape AC2 names.
- **Evidence:** `tools/govkit/selftest.py#check_remote_shapes`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-98
- **Made-by:** lease-dShippedRelease
- **Origin:** written
