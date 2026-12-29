# DEPL-dShippedRelease-64 deviation 1104 — the password test stays beside the block, since the block leaves an ssh password out

**Serves:** deviation DEPL-dShippedRelease-64

- **Departs from:** `DEPL-dShippedRelease-64@rev-4` [2 Scope S2]
- **Hand-off:** spec-to-code
- **Before:** S2 fails an address for which the block is true, the same table of shapes DEPL-dShippedRelease-63 plants.
- **After:** check_release_field asks the password test of DEPL-dShippedRelease-25 first and the block second, each with its own line. The ssh address with a password is a row of the table on which the block answers no, by the non-ssh clause of S1, and test_credential_bearing answers yes. The password test is what fails it.
- **Cause:** builder discovery
- **Reason:** The block alone would have let that address pass, which the check refused before. DEPL-dShippedRelease-97 restates the clause and then takes the password test out.
- **Evidence:** `tools/run-gates/receipt_fields.py#check_release_field`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-64
- **Made-by:** lease-dShippedRelease
- **Origin:** written
