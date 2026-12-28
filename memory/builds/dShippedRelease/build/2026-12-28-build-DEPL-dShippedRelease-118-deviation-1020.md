# DEPL-dShippedRelease-118 deviation 1020 — the owner's way out of a held review is not built, so the second half of AC2 stays owed

**Serves:** deviation DEPL-dShippedRelease-118

- **Departs from:** `DEPL-dShippedRelease-118@rev-4` [6]
- **Hand-off:** spec-to-code
- **Before:** AC2 ends on dispose-with-reason, which writes disposed, and S5 routes a held pending to the owner item of DEPL-dShippedRelease-106.
- **After:** The refusal alone. The verb and the item are of DEPL-dShippedRelease-106, which is not built, and DEPL-dShippedRelease-138 S7 takes that half of AC2 as its own AC3. The review stays pending, and running it again is the way on.
- **Cause:** builder discovery
- **Reason:** The edges of section 3 hand both off to units that come later in the build order.
- **Evidence:** `tools/loop/deploy_items.py#run_review_disposal`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-118
- **Made-by:** lease-dShippedRelease
- **Origin:** written
