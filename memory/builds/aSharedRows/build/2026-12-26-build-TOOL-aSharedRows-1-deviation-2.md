# TOOL-aSharedRows-1 deviation 2 — the third worktree of dead-on-build carries an extractor of its own

**Serves:** deviation TOOL-aSharedRows-1

- **Departs from:** `TOOL-aSharedRows-1@rev-1` [4. Design, The plants]
- **Hand-off:** spec-to-code
- **Before:** in steps 4 and 5 the third worktree holds a registry in HEAD and none on disk, then the registry restored, and nothing is said of its extractor
- **After:** its `fixture_tags.py` is `THIRD_EXTRACTOR`, uncommitted, a version no build has stored, so step 5 collects three dead versions, the first build's among them
- **Cause:** builder discovery
- **Reason:** with the extractor of its HEAD the third worktree would keep the first version live and its ledger would hold the shared rows, so a collection before the write would clear none of them and the break AC4 names would not red
- **Evidence:** `tools/playbook/gov_tag.py#run_plant`, its `dead-on-build` block; with the collection moved before the write step 5 prints rows written again and the plant exits 1
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aSharedRows-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSharedRows-1
- **Made-by:** owner
- **Origin:** written
