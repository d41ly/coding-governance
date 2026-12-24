# TOOL-dFurnishedOrders-3 deviation 938 — one line citation of the closed spec pinned to its commit

**Serves:** deviation TOOL-dFurnishedOrders-3

- **Departs from:** `TOOL-dFurnishedOrders-3@rev-5`
- **Hand-off:** spec-revised
- **Before:** section 4 cites `print_agent_lines` by a bare path and line, which later units move
- **After:** the citation names the commit it was read at; no other word moved, so the revision number stands
- **Cause:** builder discovery
- **Reason:** unit 19's pass moved the file, and the positional-citation gate reds on a bare line that no longer holds its subject
- **Evidence:** commit `a4573a326b`
- **Risk:** editorial
- **Approver:** spec writer, the gov-spec-writer pass that folded unit 19's records, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** owner
- **Origin:** written
