# TOOL-dBridgedDrive-1 deviation 2 — the tag index's conf key names the kit path

**Serves:** deviation TOOL-dBridgedDrive-1

- **Departs from:** `TOOL-dBridgedDrive-1@rev-2` [4. Design, The verdicts]
- **Hand-off:** spec-to-code
- **Before:** for a kit on another drive `derive_context` answers an absolute `kit`, and no kit file of that tree matches; the table names no change to the index's conf key, which holds `MEMORY_ROOT` and `CHARTER`
- **After:** `derive_conf_key` takes the kit path too, relative or absolute, and `read_live_versions` passes the kit path of `--gc` for each worktree, so the rows a kit outside the repository builds are served to that kit alone and `--gc` collects them; the `outside-kit` plant of `gov_tag.py --fixture` holds it
- **Cause:** review finding
- **Reason:** item H1 of the closing review: an index such a kit built was served to every worktree as complete
- **Evidence:** `memory/builds/dBridgedDrive/reviews/2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round1.md`; the plant reds over the `tag_index.py` of f8b48c9747 and is green over this pass's
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of dBridgedDrive under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dBridgedDrive-1
- **Made-by:** owner
- **Origin:** written
