# TOOL-dRedeemedHarness-10 deviation 34 — a table row cites another build's id instead of claiming it

**Serves:** deviation TOOL-dRedeemedHarness-10

- **Departs from:** `TOOL-dRedeemedHarness-10@rev-2` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the row on the answers of the aFrugalTurnstile arms opens with that build's unit id, which defines the id for this folder
- **After:** the cell reads its criteria first and the id last, so the row cites it
- **Cause:** builder discovery
- **Reason:** hygiene check 13 reds an id two build folders claim, and the close's bar met it
- **Evidence:** tools/memory-tree/corpus_ids.py
- **Risk:** editorial
- **Approver:** author, the main loop of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-10
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
