# DEPL-dShippedRelease-62 deviation 1108 — the refusal stood already, so the name and the two reads around it are what this pass builds

**Serves:** deviation DEPL-dShippedRelease-62

- **Departs from:** `DEPL-dShippedRelease-62@rev-5` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** The pass adds the refusal: the evidence of section 4 says that nothing reads install.from and no run refuses.
- **After:** DEPL-dShippedRelease-25 landed it in derive_install_source, asked by apply, adopt --write and update --write. check_install_from now holds it and gives the answer the writer records; derive_install_source is left the values alone, and adopt calls the new name with no other change.
- **Cause:** builder discovery
- **Reason:** The parent was built after this spec was grounded. The three callers keep one read of the tags each, so the answer refused on and the answer recorded are the same one.
- **Evidence:** `tools/govkit/govkit.py#check_install_from`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-62
- **Made-by:** lease-dShippedRelease
- **Origin:** written
