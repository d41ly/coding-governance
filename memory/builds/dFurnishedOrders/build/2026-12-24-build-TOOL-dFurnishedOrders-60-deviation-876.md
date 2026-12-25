# TOOL-dFurnishedOrders-60 deviation 876 — the leg-row search prints three older readers, correcting record 874

**Serves:** deviation TOOL-dFurnishedOrders-60

- **Departs from:** `TOOL-dFurnishedOrders-60@rev-3` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC20 wants git grep of read_leg_row over tools/ to print nothing, and record 874 names two readers it prints
- **After:** No parser was built. The search prints three readers older than this build's base: read_leg_row of attr_cache.py, read_leg_row22 of the govkit suite and _read_leg_rows of tag_index.py
- **Cause:** builder discovery
- **Reason:** Record 874 leaves out the third reader, which the same search prints at the pass commit
- **Evidence:** `tools/playbook/tag_index.py#_read_leg_rows` at commit b489b61351
- **Risk:** editorial
- **Approver:** author, the main loop of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-60
- **Made-by:** owner
- **Origin:** written
