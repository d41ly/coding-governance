# DEPL-dShippedRelease-99 deviation 1134 — the line for a credential that survives names the remote and says what to do

**Serves:** deviation DEPL-dShippedRelease-99

- **Departs from:** `DEPL-dShippedRelease-99@rev-3` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** The line reads: source_remote — not recorded · a credential survived the strip.
- **After:** The line reads: source_remote — not recorded · a credential in the address of origin could not be taken out: give that remote an address that holds none. The word origin is the name of the remote that was read.
- **Cause:** builder discovery
- **Reason:** The one who installs knows no strip. The line now says which remote to change and to what, and still holds no part of the address.
- **Evidence:** `tools/govkit/steps/receipt_schema_5.py#CASE_SURVIVED`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-99
- **Made-by:** lease-dShippedRelease
- **Origin:** written
