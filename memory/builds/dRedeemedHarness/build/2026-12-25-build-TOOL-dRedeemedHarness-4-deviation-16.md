# TOOL-dRedeemedHarness-4 deviation 16 — the suite header is split into short comment blocks, and three more paths are written

**Serves:** deviation TOOL-dRedeemedHarness-4

- **Departs from:** `TOOL-dRedeemedHarness-4@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names a widen record of 2026-12-24 numbered 1, and neither the long-block ledger nor the symbol map
- **After:** the header is five comment blocks of at most 12 lines (PINNED at 3cb8e49bd7), its row leaves `memory/project/untouched-long-blocks.txt`, `memory/map/generated/symbols.json` is rendered again, and the widen record is the 2026-12-25 one numbered 2 that its door wrote
- **Cause:** builder discovery
- **Reason:** a comment block a change touches may hold 12 lines (PINNED at 3cb8e49bd7) and the header held 38, so S6 could not edit it whole; the map lists every function, and the widen door dates and numbers its own record
- **Evidence:** tools/memory-tree/annotations.py#check_block_budget
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-4
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
