# TOOL-aPunctualBrief-2 deviation 1 — only the reader's own line refuses a work order

**Serves:** deviation TOOL-aPunctualBrief-2

- **Departs from:** `TOOL-aPunctualBrief-2@rev-1` [4]
- **Hand-off:** spec-to-code
- **Before:** check_brief_row passes refusal= to run_slot_reader, which raises on every exit 1
- **After:** check_brief_row passes none, and raises itself where the reader failed and its stdout opens with brief-row: unusable; any other failure is the note
- **Cause:** builder discovery
- **Reason:** python exits 1 on a traceback too, as on a broken install whose history_store.py is missing, and S5 refuses nothing where the module cannot answer; unit 1's commit check draws the same line in its deviation 2
- **Evidence:** tools/roles/handoff.py#check_brief_row
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of aPunctualBrief under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualBrief-2
- **Made-by:** lease-aPunctualBrief
- **Origin:** written
