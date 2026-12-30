# DEPL-dShippedRelease-179 deviation 1504 — a refusal of the remote ladder is searched word by word for a credential

**Serves:** deviation DEPL-dShippedRelease-179

- **Departs from:** `DEPL-dShippedRelease-179@rev-2` [4 The credential]
- **Hand-off:** spec-to-code
- **Before:** A refusal for which `test_remote_userinfo` answers True is replaced by a fixed line.
- **After:** Each word of the refusal is asked as well as the whole, by `check_userinfo`. An address of the form `user:<secret>@host:path` in `GOV_REMOTE` or `branch.<name>.remote` is then replaced too.
- **Cause:** builder discovery
- **Reason:** The pattern for that form is anchored at the start of its text, and the ladder puts words ahead of the address, so the whole refusal alone answers False and the secret was printed.
- **Evidence:** `tools/run-gates/remote_verdict.py#check_userinfo`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-179
- **Made-by:** lease-dShippedRelease
- **Origin:** written
