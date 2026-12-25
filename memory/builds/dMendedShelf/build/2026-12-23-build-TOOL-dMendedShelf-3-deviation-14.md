# TOOL-dMendedShelf-3 deviation 14 — the suite's new helper moves the map's symbol render, outside files touched

**Serves:** deviation TOOL-dMendedShelf-3

- **Departs from:** `TOOL-dMendedShelf-3@rev-2` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names tools/check-wiring.test.sh, tools/check-wiring.sh and the acceptance ledger as the pass's write set
- **After:** the pass also commits memory/map/generated/symbols.json, re-rendered by gen_map.py --write for the check_unarmed_only function the suite gains
- **Cause:** builder discovery
- **Reason:** the pre-commit map freshness leg reds STALE symbols.json on a staged shell file that defines a new function, so the render moves with the suite
- **Evidence:** tools/check-wiring.test.sh#check_unarmed_only
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-3
- **Made-by:** lease-dMendedShelf
- **Origin:** written
