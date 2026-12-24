# TOOL-dFurnishedOrders-14 deviation 747 — the spec's line citations and files touched predate this base

**Serves:** deviation TOOL-dFurnishedOrders-14

- **Departs from:** `TOOL-dFurnishedOrders-14@rev-6` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** scanCommandHeads, buildCommandView and render_handoff cited by line at base, and no generated file listed
- **After:** the seams were read by symbol at HEAD, and the pass also writes the symbol map and the build's generated records
- **Cause:** builder discovery
- **Reason:** earlier units of the build moved those files, and a new module moves the symbol map
- **Evidence:** `tools/hooks/scratch-guard.js#scanCommandHeads`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-14
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
