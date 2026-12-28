# DEPL-dShippedRelease-25 deviation 1097 — a credential takes the whole userinfo out of source_remote, not its password alone

**Serves:** deviation DEPL-dShippedRelease-25

- **Departs from:** `DEPL-dShippedRelease-25@rev-7` [2 Scope S4]
- **Hand-off:** spec-to-code
- **Before:** S4 strips the userinfo's password.
- **After:** The landed predicate test_credential_bearing decides, and the whole userinfo goes with it, so a bare token in an https address goes too. An address that still reads as bearing one is recorded as null.
- **Cause:** builder discovery
- **Reason:** S4 also says that no credential may survive the value, and a token with no password part would have. The predicate and its span already stand in the step module.
- **Evidence:** `tools/govkit/govkit.py#derive_public_remote`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-25
- **Made-by:** lease-dShippedRelease
- **Origin:** written
