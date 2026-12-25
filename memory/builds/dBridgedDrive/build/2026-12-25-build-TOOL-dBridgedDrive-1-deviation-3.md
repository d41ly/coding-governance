# TOOL-dBridgedDrive-1 deviation 3 — a block is exempt by its text

**Serves:** deviation TOOL-dBridgedDrive-1

- **Departs from:** `TOOL-dBridgedDrive-1@rev-2` [6. Acceptance criteria, AC4]
- **Hand-off:** spec-to-code
- **Before:** a bare call inside the block is clean, the block being what sits between its two markers
- **After:** it is clean only where the text between the markers, CR stripped, equals the block of `rel_path.py` itself; a call in any other marked block is a hit that says the block is not the canonical text, whatever else would clear it
- **Cause:** review finding
- **Reason:** item M1 of the closing review: a copy that had lost its `try` read clean, and so did any function put between the two markers
- **Evidence:** `memory/builds/dBridgedDrive/reviews/2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round1.md`; three plants of part 3e red over the `rel_path.py` of f8b48c9747
- **Risk:** stricter
- **Approver:** author, the gov-builder fix pass of dBridgedDrive under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dBridgedDrive-1
- **Made-by:** owner
- **Origin:** written
