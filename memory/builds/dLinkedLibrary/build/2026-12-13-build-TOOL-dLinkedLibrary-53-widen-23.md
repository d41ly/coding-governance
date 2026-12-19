# TOOL-dLinkedLibrary-53 widen 23 — dead-path-waivers widened

**Serves:** widen TOOL-dLinkedLibrary-53

- **Population:** dead-path-waivers
- **Keys:** `{prefix}/memory-tree/check-memory-hygiene.sh	echo "memory-hygiene: the §10 lookup cutoff is SKIPPED — this is a shallow repository, whose cut history cannot show the commit that deleted codebase-map/reuse_lookup.py, so §10 probe results are graded as before it." >&2`, `{prefix}/memory-tree/check-memory-hygiene.sh	c12_lcut=$(git log -1 --diff-filter=D --format=%cs -- '*codebase-map/reuse_lookup.py' 2>/dev/null || true)`, `{prefix}/memory-tree/check-memory-hygiene.test.sh	: > tools/codebase-map/reuse_lookup.py`, `{prefix}/memory-tree/check-memory-hygiene.test.sh	git rm -q tools/codebase-map/reuse_lookup.py`
- **Reason:** check 12's lookup cutoff derives its date from the commit that deleted the lookup, so its arm and its suite's cutoff cases spell the deleted name (TOOL-dLinkedLibrary-3 S2, What keeps the name)
- **Caused-by:** TOOL-dLinkedLibrary-53
