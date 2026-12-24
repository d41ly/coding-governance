# TOOL-dFurnishedOrders-10 deviation 783 — the cited lines have moved

**Serves:** deviation TOOL-dFurnishedOrders-10

- **Departs from:** `TOOL-dFurnishedOrders-10@rev-6` [2. Scope S1 S5 S6 S8, 4. The orientation class, 10. Reuse audit]
- **Hand-off:** spec-to-code
- **Before:** the spec places its seams in `tools/roles/handoff.py`, `tools/runlog/extract.py`, `tools/runlog/runlog.py` and `help/roles.md` by line
- **After:** the same symbols and the same help section, found by name at the base of this pass
- **Cause:** builder discovery
- **Reason:** units built since the spec moved every one of those lines; no cited symbol is gone
- **Evidence:** `tools/roles/handoff.py#write_agent_ledger`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-10
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
