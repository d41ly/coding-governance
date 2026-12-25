# TOOL-aLapsedWaiver-3 deviation 13 — what has landed is read from every best merge base, and the check of the debt file reads the range that a write would judge

**Serves:** deviation TOOL-aLapsedWaiver-3

- **Departs from:** TOOL-aLapsedWaiver-3@rev-3 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** `derive_landed_point` returns one sha, the merge base of HEAD and the tip. The state table of the two verbs has no row for a history with several. The check of an unchanged file costs a few git calls and one read of the specs.
- **After:** `derive_landed_points` returns every best merge base. The leg lists what any of them holds past the mark, the check takes a mark, a row and a landing that any of them holds, and `derive_landing` walks from each. With more than one `--debt-write` prints `nothing written` with their names, leaves the file as it is and exits 0, also over a cut log, which the check still refuses. The check reads the log past the mark on each run, and the whole one where there is no valid mark, so that a cut log is a refusal in every state, as the state table asks. `render_points`, `derive_valid_mark` and `read_landed_range` are new.
- **Cause:** review finding
- **Reason:** git prints one of several merge bases, so a true mark was called false and landed commits were in neither list. The check compared no log once every row had landed.
- **Evidence:** items M3 and M5 of `memory/builds/aLapsedWaiver/reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-diff-review-round1.md`, and the arms over the fixtures `cross` and `debt15c` in `tools/memory-tree/routed_commits.py`.
- **Risk:** stricter
- **Approver:** author, the gov-builder fix pass of TOOL-aLapsedWaiver-2, under `build.divergence` at `proceed-recorded`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLapsedWaiver-2
- **Made-by:** owner
- **Origin:** written
