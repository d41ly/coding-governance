# TOOL-dIndexedDesign-14 deviation 578 — a precision of nineteen percent needs more names than three cases can hold

**Serves:** deviation TOOL-dIndexedDesign-14

- **Departs from:** `TOOL-dIndexedDesign-14@rev-7` [§6 AC3]
- **Hand-off:** spec-to-code
- **Before:** A three-case fixture prints `unarmed — precision` for 19%
- **After:** The three-case fixture carries the armed, refused and equal-hits readings, and a five-case one the 19% reading
- **Cause:** builder discovery
- **Reason:** At most five names per case leaves three cases with too few names for any count of hits to read 19%
- **Evidence:** tools/workflows/replay_scorer.py#measure_class_verdict
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-14
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
