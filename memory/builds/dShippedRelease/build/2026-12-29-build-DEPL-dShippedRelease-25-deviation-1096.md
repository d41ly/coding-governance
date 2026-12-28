# DEPL-dShippedRelease-25 deviation 1096 — the refusal of install.from is asked before the first write, and a rollback is never refused

**Serves:** deviation DEPL-dShippedRelease-25

- **Departs from:** `DEPL-dShippedRelease-25@rev-7` [2 Scope S3]
- **Hand-off:** spec-to-code
- **Before:** S3 refuses the install inside derive_receipt_fields, which each writer calls when it writes the receipt, and rules nothing on update or rollback.
- **After:** derive_install_source answers before apply, adopt and update write anything, whatever schema the receipt is at, and derive_receipt_fields takes its answer. A rollback records what it finds. The policy is read only where a tag exists and none is at the commit.
- **Cause:** builder discovery
- **Reason:** A refusal at the receipt leaves the kit files written and staged with no receipt. A target that could not roll back could never leave a release. Reading no policy without a tag is what lets a gov with no policy kit beside it install.
- **Evidence:** `tools/govkit/govkit.py#derive_install_source`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-25
- **Made-by:** lease-dShippedRelease
- **Origin:** written
