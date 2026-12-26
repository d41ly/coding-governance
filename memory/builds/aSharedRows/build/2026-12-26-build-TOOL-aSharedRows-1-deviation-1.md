# TOOL-aSharedRows-1 deviation 1 — two more standing plants spell the row tables and are re-keyed

**Serves:** deviation TOOL-aSharedRows-1

- **Departs from:** `TOOL-aSharedRows-1@rev-1` [4. Design, The plants]
- **Hand-off:** spec-to-code
- **Before:** the plants whose SQL moves to the ledgers are listed as `schema`, `two-versions`, `outside-kit`, `gc-predates`, `released-rows`, `released-cost`, `dead-versions` and `named-probe`
- **After:** `memory-records` and `extractor-removed` move too: the first joins the blob rows through `TEXT_JOIN`, the second counts the removed extractor's rows through `blob_parsed`; each exits 0
- **Cause:** builder discovery
- **Reason:** both read a column of `blob_row` that the new layout drops, so each would raise; neither is in the list or in AC6
- **Evidence:** `tools/playbook/gov_tag.py#run_plant`, its `memory-records` and `extractor-removed` blocks
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aSharedRows-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSharedRows-1
- **Made-by:** owner
- **Origin:** written
