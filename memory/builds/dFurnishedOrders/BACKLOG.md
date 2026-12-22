# dFurnishedOrders — asks

## Asks

- TOOL-dFurnishedOrders-21 · filed 2026-10-21 · build every roster unit of this build from its spec, filed by the opening so the spec run closes by carry-forward with each unit's spec header advancing this ask (README rule 1) · accept every unit of the README's `roster:units` pair is built from its spec and CLOSED, the last one's header carrying `closes` for this ask
- TOOL-dFurnishedOrders-62 · filed 2026-11-22 · THE CODE SLOT HAS NO RECORD. TOOL-dFurnishedOrders-17 renders the work order's `code` slot from TOOL-dTotalRecall-8's `code` record, and TOOL-dTotalRecall-8 lost its own re-timing and is retired WONTDO (`memory/builds/dTotalRecall/build/2026-11-22-build-TOOL-dTotalRecall-8-deviation-83.md`), so no record and no `neighbourhood` reader land (asks TOOL-dTotalRecall-102 and -103 stay open) · accept TOOL-dFurnishedOrders-17 is re-grounded on a code source that exists, or the owner re-designs the record and dTotalRecall lands it
- TOOL-dFurnishedOrders-64 · filed 2026-12-22 · THE BREAKER'S REFUSAL ANSWERS NO HANDED ROW. tools/runtime/breaker.py#write_breaker_return writes a refusal with no upstream field, and since TOOL-dFurnishedOrders-24 tools/roles/roles_lib.py#check_return requires a refusal to answer every row its order handed, so a breaker refusal returned verbatim is sent back; read from the code, not run · accept a breaker refusal returned verbatim under an order handing rows passes the return check, or the record says why it is sent back
- TOOL-dFurnishedOrders-65 · filed 2026-12-22 · a writer role handed a whole file as an excerpt cannot edit it: answered-calls.js refuses the Read of it, and the Edit tool refuses a file its session never read · accept a role whose allowance holds the handed path may Read it once under refuse, and answered-calls.test.sh holds a row for that read and one for a read-only role's

## Dispositions

- SEV · TOOL-dFurnishedOrders-21 · MED · the build's units stay unbuilt and its owned gaps open
- SEV · TOOL-dFurnishedOrders-62 · MED · the `code` slot renders from a record that will not exist
- DEFERRED · TOOL-dFurnishedOrders-21 · until TOOL-dFurnishedOrders-61 · the spec run carries every unit forward DEFERRED against this ask, each spec header advancing it; the build run builds them, and its last unit in build order, TOOL-dFurnishedOrders-61 at order 33 today, closes it (README rule 1)
- KEEP · TOOL-dBoundRoles-73 · carried open past its build's close: its DEFERRED hold on TOOL-dFurnishedOrders-19 released when that unit closed. The unit builds the schema as `render_return_schema` and owns it, while the ask's accept amends TOOL-dBoundRoles-5, which is CLOSED and frozen, so the answer is the closing reader's
- SEV · TOOL-dFurnishedOrders-64 · LOW · an agent the breaker ended spends a retry answering rows it was told to stop on
- KEEP · TOOL-dBoundRoles-70 · carried open past its build's close: its DEFERRED hold on TOOL-dFurnishedOrders-6 released when that unit closed. The unit wires the answered-call hook over TOOL-dFurnishedOrders-14's matcher and owns it, while the ask's accept amends TOOL-dBoundRoles-13 §3, which is CLOSED and frozen, so no pass of this build edits it
- SEV · TOOL-dFurnishedOrders-65 · LOW · it costs a write through Bash or a policy change, and no work order hands a whole product file today
- KEEP · TOOL-dBoundRoles-71 · carried open past its build's close: its DEFERRED hold on TOOL-dFurnishedOrders-9 released when that unit closed. TOOL-dBoundRoles-20 built the arm as `check_role_acts` and TOOL-dFurnishedOrders-9 defers to it, building no `check_role_coverage`, so the ask's accept names an owner that is no longer right; its re-wording or its close is the main loop's
