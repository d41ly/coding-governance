# DEPL-dShippedRelease-7 deviation 1117 — the credential helper answers for the row's host over https alone

**Serves:** deviation DEPL-dShippedRelease-7

- **Departs from:** `DEPL-dShippedRelease-7@rev-5` [4 Design The remote read]
- **Hand-off:** spec-to-code
- **Before:** The row gets one helper back, credential adopter-<key>, which runs read_secret_ref.
- **After:** The helper is given the secret home and the row's host, and answers only for that host over https. It is attached to every https row, since only the helper may ask whether the reference resolves. Under env-injected it answers nothing, the emptied environment holding no secret.
- **Cause:** builder discovery
- **Reason:** git asks a helper for the host it was redirected to, so an unbound helper could hand an adopter's secret to another host.
- **Evidence:** `tools/govkit/adopter_reading.py#print_credential`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-7
- **Made-by:** lease-dShippedRelease
- **Origin:** written
