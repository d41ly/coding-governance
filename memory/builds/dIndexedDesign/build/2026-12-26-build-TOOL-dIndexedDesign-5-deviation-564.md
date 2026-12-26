# TOOL-dIndexedDesign-5 deviation 564 — the scouted-seam input is not yet an allow-list

**Serves:** deviation TOOL-dIndexedDesign-5

- **Departs from:** `TOOL-dIndexedDesign-5@rev-6` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** S6 calls case_input an allow-list, then has the scouted-seam instance hand every key of a case but ground_truth and control
- **After:** derive_scouted_seam_input hands every key but those two, as the instance's own sentence says, and its docstring and the help page say a key written from the answer still passes
- **Cause:** builder discovery
- **Reason:** The two sentences cannot both hold; TOOL-dIndexedDesign-31 owns the list of keys a scout may see and builds one step after this unit, so the hook keeps the body that unit replaces, and the live run of AC10 waits for it
- **Evidence:** tools/workflows/replay_scorer.py#derive_scouted_seam_input
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-5
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
