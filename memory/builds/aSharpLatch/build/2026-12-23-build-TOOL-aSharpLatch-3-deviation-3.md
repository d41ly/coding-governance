# TOOL-aSharpLatch-3 deviation 3 — the probe's git command names the folder, since `/*` in the prompt hides code from the map

**Serves:** deviation TOOL-aSharpLatch-3

- **Departs from:** `TOOL-aSharpLatch-3@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** step 6 of the probe runs git ls-files with a pathspec that ends in the folder and a star pattern for .md, and counts every line but INDEX.md
- **After:** the pathspec ends at the folder, and step 6 counts every line ending in .md but INDEX.md
- **Cause:** builder discovery
- **Reason:** the prompt is a string in the harness script, and a slash before a star reads there as the start of a comment to the codebase map, which strips comments without reading strings; with the text as written, renderSlots and renderHarnessPrompt left memory/map/generated/symbols.json for both harness files
- **Evidence:** tools/codebase-map/map_lib.py#_BLOCK_COMMENT_RE
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aSharpLatch under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSharpLatch-3
- **Made-by:** owner
- **Origin:** written
