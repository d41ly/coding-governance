# TOOL-dLinkedLibrary-53 widen 32 — corpus-path-unresolved widened

**Serves:** widen TOOL-dLinkedLibrary-53

- **Population:** corpus-path-unresolved
- **Keys:** `memory/project/dead-path-waivers.txt	tools/codebase-map/reuse_lookup.py`
- **Reason:** the dead-path waiver rows unit 53's widen-23 added quote the fixture text that names reuse_lookup.py, which unit 3 retired; a waiver row must spell the text it waives, so the ledger itself cites the dead path; found at the VERIFYING bar of 3a01b89b
- **Caused-by:** TOOL-dLinkedLibrary-53
