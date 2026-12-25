# TOOL-dFurnishedOrders-57 deviation 864 — the guards waiver grammar stands in the checker, not in the waiver file's header

**Serves:** deviation TOOL-dFurnishedOrders-57

- **Departs from:** `TOOL-dFurnishedOrders-57@rev-5` [10. Reuse audit]
- **Hand-off:** spec-to-code
- **Before:** The reuse audit cites the [guards] waiver grammar in the header of memory/project/spec-token-waivers.txt
- **After:** The pass read the leg-and-path token from the checker, which composes it, since the header of that file declares the ledger, its key and its direction alone
- **Cause:** builder discovery
- **Reason:** The file is a ratchet ledger whose one header line states no token grammar
- **Evidence:** `tools/check-spec-tokens.py#scan_live_spec`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-57
- **Made-by:** owner
- **Origin:** written
