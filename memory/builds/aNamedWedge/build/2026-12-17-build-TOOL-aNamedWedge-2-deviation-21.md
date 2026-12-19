# TOOL-aNamedWedge-2 deviation 21 — the landing bar's annotation pass tagged facts and pinned citations after the unit's first pass

**Serves:** deviation TOOL-aNamedWedge-2

- **Departs from:** `TOOL-aNamedWedge-2@rev-1`
- **Hand-off:** spec-revised
- **Before:** the spec's measured counts and stated durations carried no PINNED or DERIVED tag, and its line citations named no blob.
- **After:** each such fact carries its PINNED or DERIVED tag and each line citation names the blob it was read at; no criterion, scope line or behaviour changed.
- **Cause:** review finding
- **Reason:** the aNamedWedge landing bar's positional and fact-pin legs went red on the untagged facts and bare citations, and 8573f699 fixed them in the spec after the unit's first pass, which moved the spec with no deviation record to join the move.
- **Evidence:** `git show 8573f699 -- memory/builds/aNamedWedge/spec` changes only tags, blob pins and one record-table row; the dLinkedLibrary landing bar at 845b0da1 named this unit's missing record under routed commits' deviation check.
- **Risk:** editorial
- **Approver:** author, the dLinkedLibrary run's main loop reconciling main's landing, under the owner's "Fix the red and land"
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedWedge-2
