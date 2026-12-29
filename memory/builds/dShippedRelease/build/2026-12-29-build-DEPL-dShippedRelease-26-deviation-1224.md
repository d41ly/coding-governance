# DEPL-dShippedRelease-26 deviation 1224 — a record of the other kind is passed over and a green over another manifest is unverified

**Serves:** deviation DEPL-dShippedRelease-26

- **Departs from:** `DEPL-dShippedRelease-26@rev-8` [4 The four values]
- **Hand-off:** spec-to-code
- **Before:** Under `held` and `bar` alike `verify` reads the record at or behind the SHA.
- **After:** It reads the newest record whose `kind` is the value's own, and a green one whose `manifest_blob` is not the commit's reads `unverified`, while a red one stays `red`.
- **Cause:** builder discovery
- **Reason:** The record holds both fields and the spec says no reader of them. A held half is no bar, and a green over other legs says nothing of the ones the commit has.
- **Evidence:** `tools/run-gates/platform_matrix.py#derive_record_state`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-26
- **Made-by:** lease-dShippedRelease
- **Origin:** written
