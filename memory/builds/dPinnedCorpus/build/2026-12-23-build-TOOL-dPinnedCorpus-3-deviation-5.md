# TOOL-dPinnedCorpus-3 deviation 5 — the header advances TOOL-dCalibratedLens-50 rather than closing it, so the ask stays open until the daily held job is seen green

**Serves:** deviation TOOL-dPinnedCorpus-3

- **Departs from:** TOOL-dPinnedCorpus-3@rev-1 [header]
- **Hand-off:** spec-revised
- **Before:** the status header's tail carries `closes TOOL-dCalibratedLens-50`, so the spec going CLOSED closes the ask under builds mode.
- **After:** the tail carries `advances TOOL-dCalibratedLens-50` in its place. The ask stays open, and a later record closes it once its accept line, the daily held job green at the tip after landing, is observed.
- **Cause:** owner ruling
- **Reason:** the ask's accept line can only be observed after this build lands, and the drift-audit records leg needs this spec CLOSED before the push; the owner chose on 2026-12-23 to hold the ask open rather than let the spec close it early.
- **Evidence:** the owner's answer in session d5b2070e on node d, 2026-12-23, "Hold two asks open", to the question whether to close the four specs and let TOOL-dGroundRules-100 and TOOL-dCalibratedLens-50 close before the daily held job confirms them.
- **Risk:** editorial
- **Approver:** owner, session d5b2070e
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dPinnedCorpus-3
- **Made-by:** lease-dPinnedCorpus
- **Origin:** written
