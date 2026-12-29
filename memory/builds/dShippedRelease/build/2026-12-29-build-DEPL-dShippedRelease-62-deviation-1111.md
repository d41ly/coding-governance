# DEPL-dShippedRelease-62 deviation 1111 — the symbol map is rendered again, beyond the files the list names

**Serves:** deviation DEPL-dShippedRelease-62

- **Departs from:** `DEPL-dShippedRelease-62@rev-5` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The list names four files.
- **After:** memory/map/generated/symbols.json gains check_install_from and the case functions, and the build's generated indexes gain this pass's records.
- **Cause:** builder discovery
- **Reason:** Each is a generated file that the change stales, and no open unit holds one.
- **Evidence:** `memory/map/generated/symbols.json`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-62
- **Made-by:** lease-dShippedRelease
- **Origin:** written
