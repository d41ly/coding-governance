# DEPL-dBlankedReceipt-5 widen 4 — dead-path-waivers widened

**Serves:** widen DEPL-dBlankedReceipt-5

- **Population:** dead-path-waivers
- **Keys:** `{prefix}/memory-tree/check-memory-hygiene.sh	c12_lrow=$(git log -1 --diff-filter=D --format='%H %cs' $c12_tips -- '*/reuse_lookup.py' 2>/dev/null || true)`, `{prefix}/memory-tree/check-memory-hygiene.test.sh	_lk=kits/map/reuse_lookup.py`
- **Reason:** the engine line searches the history of both parents FOR the deletion of reuse_lookup.py and the suite line names the fixture file that deletion takes out, so the gone name is the query and the fixture, not a pointer a reader follows
- **Caused-by:** DEPL-dBlankedReceipt-5
