# DEPL-dShippedRelease-67 deviation 1179 — the case of the install order fails on an order that ignores requires, not on a second selection

**Serves:** deviation DEPL-dShippedRelease-67

- **Departs from:** `DEPL-dShippedRelease-67@rev-3` [7 Gates]
- **Hand-off:** spec-to-code
- **Before:** The New arm line gives a second selection in `cmd_install` as the failing case of all four plants.
- **After:** A second selection reds AC1, AC2 and AC3. AC4 reds where `derive_install_order` sorts by name alone, over a planted `requires` that runs against the alphabet.
- **Cause:** builder discovery
- **Reason:** `cmd_apply` orders whatever ids it is handed by `derive_install_order`, so a second selection comes out in the right order and AC4 cannot see it.
- **Evidence:** `tools/govkit/kit_walk.py#check_order_case`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-67
- **Made-by:** lease-dShippedRelease
- **Origin:** written
