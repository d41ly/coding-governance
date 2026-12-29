# DEPL-dShippedRelease-76 deviation 1155 — the code map is re-rendered for the new functions

**Serves:** deviation DEPL-dShippedRelease-76

- **Departs from:** `DEPL-dShippedRelease-76@rev-3` [4 Design Files touched]
- **Hand-off:** spec-to-code
- **Before:** tools/govkit/offer.py is the one file touched.
- **After:** memory/map/generated/symbols.json follows, written by gen_map.py --write.
- **Cause:** builder discovery
- **Reason:** The map lists each function of a mapped file, so new ones stale it.
- **Evidence:** `tools/codebase-map/gen_map.py#main`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-76
- **Made-by:** lease-dShippedRelease
- **Origin:** written
