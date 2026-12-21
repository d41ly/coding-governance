# TOOL-dLightToll-5 deviation 4 — the inventory omits the pool's width constant and the suite's one helper

**Serves:** deviation TOOL-dLightToll-5

- **Departs from:** `TOOL-dLightToll-5@rev-1` [§4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory names the variable and the record line kind, and says no function is added
- **After:** the checker also gains the constant PACKET_WORKERS, 4, and its suite the helper run_packet_checker; the checker and the driver gain no function
- **Cause:** builder discovery
- **Reason:** the one-worker staged break of the spec's New arm needs one named place to change, and seven runs of the same fixture share one body
- **Evidence:** `tools/check-spec-tokens.py#PACKET_WORKERS`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-5
- **Made-by:** owner
- **Origin:** written
