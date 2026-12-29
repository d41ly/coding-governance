# DEPL-dShippedRelease-97 deviation 1112 — the password test stays behind the block, since two malformed shapes pass the block alone

**Serves:** deviation DEPL-dShippedRelease-97

- **Departs from:** `DEPL-dShippedRelease-97@rev-3` [2 Scope S2]
- **Hand-off:** spec-to-code
- **Before:** S2 makes the block the whole of the password test, and says that no shape the test failed passes. Over a malformed address the two do not hold together.
- **After:** check_release_field asks the block first, whose one line now names a user name, a token or a password. The password test of DEPL-dShippedRelease-25 is asked after it, with a line of its own. It alone fails a password behind an `@` that opens the userinfo, and one behind the first `@` of an ssh userinfo.
- **Cause:** builder discovery
- **Reason:** The goal asks that every shape the check failed before still fails. The block and test_credential_bearing match the userinfo to its first `@` and answer no for both shapes. Changing that pattern at one end alone would part the two, and DEPL-dShippedRelease-98 takes both ends together.
- **Evidence:** `tools/run-gates/receipt_fields.py#check_release_field`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-97
- **Made-by:** lease-dShippedRelease
- **Origin:** written
