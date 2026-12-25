# TOOL-dFurnishedOrders-57 deviation 863 — a waiver row's reason names its widen record, not its spec

**Serves:** deviation TOOL-dFurnishedOrders-57

- **Departs from:** `TOOL-dFurnishedOrders-57@rev-5` [5. Production-readiness checklist]
- **Hand-off:** spec-to-code
- **Before:** The observability line says each waiver reason names its spec and the unit that wrote it
- **After:** No row moves: the reason column holds the name of the widen record, which carries the unit id, and the specs are named by asks TOOL-dFurnishedOrders-68 and TOOL-dFurnishedOrders-69, which that record cites
- **Cause:** builder discovery
- **Reason:** The ledger format gives a widened row its record and no prose, and section 4 leaves this pass no row to write
- **Evidence:** `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-50-widen-63.md#Reason`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-57
- **Made-by:** owner
- **Origin:** written
