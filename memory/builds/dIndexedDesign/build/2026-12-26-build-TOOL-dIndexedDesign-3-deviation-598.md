# TOOL-dIndexedDesign-3 deviation 598 — one helper hands both list sites their revision

**Serves:** deviation TOOL-dIndexedDesign-3

- **Departs from:** `TOOL-dIndexedDesign-3@rev-7` [§4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** the Inventory mints derive_conf_rev alone, and each list site derives its flag from the run-state file
- **After:** read_list_rev reads the three facts, calls derive_conf_rev and sets the flag for both sites, and a pinned base that does not resolve in this clone passes no flag
- **Cause:** builder discovery
- **Reason:** two sites would hold one derivation twice, and a base a shallow clone lacks would turn a list that read the landed revision into a refusal that holds the close
- **Evidence:** tools/unattended/unattended.sh#read_list_rev
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-3
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
