# DEPL-dShippedRelease-117 deviation 1011 — the arm of the shape read plants the real line inline and opens no tracked report

**Serves:** deviation DEPL-dShippedRelease-117

- **Departs from:** `DEPL-dShippedRelease-117@rev-5` [7]
- **Hand-off:** spec-to-code
- **Before:** The first New arm of section 7 covers AC3 over the tracked report.
- **After:** The arm facts-shape holds the line of that report inline, over a table of as many confirmed rows, and AC3 itself was run once by hand over the tracked file.
- **Cause:** builder discovery
- **Reason:** The self-test ships with the kit and reads inline fixtures alone, so an arm that opens a record of this repository would fail in an adopter's. DEPL-dShippedRelease-138 S28 asks for the same.
- **Evidence:** `tools/workflows/review_replay.py#run_selftest`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-117
- **Made-by:** lease-dShippedRelease
- **Origin:** written
