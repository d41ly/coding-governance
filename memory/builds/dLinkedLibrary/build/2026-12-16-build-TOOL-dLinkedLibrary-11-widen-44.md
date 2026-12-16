# TOOL-dLinkedLibrary-11 widen 44 — dead-path-waivers widened

**Serves:** widen TOOL-dLinkedLibrary-11

- **Population:** dead-path-waivers
- **Keys:** `{prefix}/memory-tree/check-memory-hygiene.sh	c12_ldel=$(git log -1 --diff-filter=D --format=%H -- '*/reuse_lookup.py' 2>/dev/null || true)`
- **Reason:** the line searches history FOR the deletion of reuse_lookup.py, so the gone name is the query itself, not a pointer a reader follows
- **Caused-by:** TOOL-dLinkedLibrary-11
