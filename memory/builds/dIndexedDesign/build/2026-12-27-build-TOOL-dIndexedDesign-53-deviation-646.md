# TOOL-dIndexedDesign-53 deviation 646 — the deployer's guide still counted the harnesses in words the grep does not match

**Serves:** deviation TOOL-dIndexedDesign-53

- **Departs from:** `TOOL-dIndexedDesign-53@rev-3` [§6 AC14]
- **Hand-off:** spec-to-code
- **Before:** the count reads `three harnesses` or `all three ship`, and the grep finds what is left of it
- **After:** the guide said `three of the harnesses`, which the grep passes, and now names no count
- **Cause:** builder discovery
- **Reason:** `TOOL-dIndexedDesign-5` reworded the sentence when its harness joined the workflow table, so the grep read clean over a count that S19 drops
- **Evidence:** `WIRE-INTO-PROJECT.md`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-53
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
