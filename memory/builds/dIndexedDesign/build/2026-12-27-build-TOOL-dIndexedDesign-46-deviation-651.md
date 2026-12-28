# TOOL-dIndexedDesign-46 deviation 651 — the spec-token suite is written beside the declared set

**Serves:** deviation TOOL-dIndexedDesign-46

- **Departs from:** `TOOL-dIndexedDesign-46@rev-7` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** the declared write set holds no spec-token suite, and the closing review places the arms of M8 and M9 there
- **After:** tools/check-spec-tokens.test.sh gains the two arms, and its tally probe takes the store's key from derive_tally_code
- **Cause:** builder discovery
- **Reason:** that probe spelled the old key's file list, so the wider key would have reddened it, and no open unit holds the file
- **Evidence:** tools/memory-tree/design_lib.py#derive_tally_code
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-46
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
