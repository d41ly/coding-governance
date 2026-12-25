# TOOL-dFullSatchel-2 deviation 2 — the unit's close also renders the TOOL backlog shard

**Serves:** deviation TOOL-dFullSatchel-2

- **Departs from:** `TOOL-dFullSatchel-2@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the build README and memory/LIVE.md as the index generator's only renders
- **After:** The commit also carries memory/backlog/TOOL.md, which the same generator run rewrote
- **Cause:** builder discovery
- **Reason:** closing the unit changes the state the generator renders for the ask it closes, TOOL-dKeptSession-11
- **Evidence:** memory/backlog/TOOL.md#TOOL-dKeptSession-11
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFullSatchel under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFullSatchel-2
- **Made-by:** owner
- **Origin:** written
