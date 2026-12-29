# DEPL-dShippedRelease-7 deviation 1113 — a receipt in source mode below schema 5 reads source

**Serves:** deviation DEPL-dShippedRelease-7

- **Departs from:** `DEPL-dShippedRelease-7@rev-5` [4 Design Rollout]
- **Hand-off:** spec-to-code
- **Before:** Gov's own receipt is source mode, so gov's tick reads source.
- **After:** test_source_receipt answers yes on install_from source, or on mode source, in both programs.
- **Cause:** builder discovery
- **Reason:** Gov's own receipt is at schema 4, where read_receipt_release answers any-commit and no address, so the text as written would read unverified.
- **Evidence:** `tools/run-gates/check_currency.py#test_source_receipt`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-7
- **Made-by:** lease-dShippedRelease
- **Origin:** written
