# TOOL-dIndexedDesign-13 deviation 562 — the decompose row is edited before unit 8 arms it

**Serves:** deviation TOOL-dIndexedDesign-13

- **Departs from:** `TOOL-dIndexedDesign-13@rev-6` [§2 preamble]
- **Hand-off:** spec-to-code
- **Before:** TOOL-dIndexedDesign-8 S11 arms the row of item.design.decompose before S6 adds its upstream entry
- **After:** S6 is built on the row as it stands, its probe stand-in route kept
- **Cause:** builder discovery
- **Reason:** TOOL-dIndexedDesign-8 is held for the owner and the two edits touch different fields of the row
- **Evidence:** tools/loop/loop.toml
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-13
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
