# TOOL-dBridgedDrive-1 deviation 4 — the tree census refuses from outside, and each outside test is armed by half

**Serves:** deviation TOOL-dBridgedDrive-1

- **Departs from:** `TOOL-dBridgedDrive-1@rev-2` [4. Design, The callers that test for outside]
- **Hand-off:** spec-to-code
- **Before:** seven callers test for a path outside their root, six of them Python, and section 7 runs their arms under a `relpath` that raises alone
- **After:** `scan_bare_calls` is an eighth: over the tree it raises `OSError` where its own directory is outside the root, exit 2; part 2u runs its whole table a second time under a `relpath` that answers a `..`-led path, the adopter's lines at `..` and at `../x`, and a path inside the root is its positive control
- **Cause:** review finding
- **Reason:** items M2 and M3 of the closing review: the census read red on a clean tree through a junction, and no arm fed any caller the `..` half of its test
- **Evidence:** `memory/builds/dBridgedDrive/reviews/2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round1.md`; each half of each caller's test, removed in a scratch clone, reds its own row
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of dBridgedDrive under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dBridgedDrive-1
- **Made-by:** owner
- **Origin:** written
