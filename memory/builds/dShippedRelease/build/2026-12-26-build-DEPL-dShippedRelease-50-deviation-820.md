# DEPL-dShippedRelease-50 deviation 820 — read_build_rows is minted here, as the edge hands it off

**Serves:** deviation DEPL-dShippedRelease-50

- **Departs from:** `DEPL-dShippedRelease-50@rev-4` [4, Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory mints `test_spec_run_landing` alone, while section 3 hands `read_build_rows` to DEPL-dShippedRelease-69.
- **After:** `read_build_rows` lands here as the one reader of the units region, its Status cell counted from the right, and `read_build_status` calls it too.
- **Cause:** builder discovery
- **Reason:** the function is absent at HEAD, the exemption needs each row's status, and a second parser of the region would answer one question twice.
- **Evidence:** `tools/loop/deploy_items.py#read_build_rows`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-50
- **Made-by:** lease-dShippedRelease
- **Origin:** written
