# TOOL-aSkippedRung-1 deviation 2 — the class arm ran longer than the minute AC6 allows it

**Serves:** deviation TOOL-aSkippedRung-1

- **Departs from:** TOOL-aSkippedRung-1@rev-1 [§6 AC6]
- **Hand-off:** spec-to-code
- **Before:** the arm costs under a minute.
- **After:** the arm is built as §4 states it, and two direct runs took 88 s and 77 s, each beside another probe on the same node. (DERIVED from the builder probe, node a, 2026-12-26)
- **Cause:** builder discovery
- **Reason:** the arm does what §4 lists and nothing more, one planned copy, one commit and five witness spawns. No run on an idle node was measured, so the cost there is not known.
- **Evidence:** `check_needs_kit_rows` called directly over this tree, 88 s with two `ok` lines, and over a scratch clone with the two `needs-kit` lines taken out, 77 s with two `FAIL` lines. (DERIVED from the builder probe, node a, 2026-12-26)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aSkippedRung under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSkippedRung-1
- **Made-by:** owner
- **Origin:** written
