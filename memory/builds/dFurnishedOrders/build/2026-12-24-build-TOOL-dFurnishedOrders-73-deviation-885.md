# TOOL-dFurnishedOrders-73 deviation 885 — the reach table leads with the token, so no foreign id anchors in this build

**Serves:** deviation TOOL-dFurnishedOrders-73

- **Departs from:** `TOOL-dFurnishedOrders-73@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The table of the guards join's hits puts the spec's id in its first column
- **After:** The table puts the token first and the spec's id second, its rows and their order unchanged
- **Cause:** builder discovery
- **Reason:** Hygiene check 13 reads a table row's leading id as a claim of this build, so three ids of aOrientedCast and aScoutedSeam read as claimed twice
- **Evidence:** `tools/memory-tree/corpus_ids.py` as check 13 runs it, over commit e1604612d4
- **Risk:** editorial
- **Approver:** author, the main loop of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-73
- **Made-by:** owner
- **Origin:** written
