# TOOL-dFurnishedOrders-37 deviation 853 — the untimed count reaches the turns verb through extract.py

**Serves:** deviation TOOL-dFurnishedOrders-37

- **Departs from:** `TOOL-dFurnishedOrders-37@rev-8` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The files touched name tools/runlog/runlog.py and its self-test for the untimed line, and no extract.py
- **After:** scan_owner_turns of tools/runlog/extract.py returns its events and the untimed count together, and cmd_turns prints that count
- **Cause:** builder discovery
- **Reason:** The verb reads its events through scan_owner_turns, which dropped the count extract_session keeps, so the line had no source without that edit
- **Evidence:** `tools/runlog/extract.py#scan_owner_turns`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-37
- **Made-by:** owner
- **Origin:** written
