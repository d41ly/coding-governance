# DEPL-dShippedRelease-98 deviation 1141 — unit 64's spec is not edited, and the block's own docstring says what S3 asks

**Serves:** deviation DEPL-dShippedRelease-98

- **Departs from:** `DEPL-dShippedRelease-98@rev-3` [2 S3, 4 Evidence and Supersedes]
- **Hand-off:** spec-to-code
- **Before:** Section 10 of DEPL-dShippedRelease-64 reads as corrected, and section 5 of it holds the sentence that the shared plant table keeps the two predicates agreed.
- **After:** Section 5 was corrected by that spec's own rev-5 and holds the quoted sentence no more. The first sentence of its section 10 still calls the predicate the seam reused. This pass leaves it, and the docstring of tools/lib/remote_userinfo.py says that the block is a copy that reuses nothing at run time and that the table is what keeps the two agreed.
- **Cause:** builder discovery
- **Reason:** A builder edits no spec, and a closed one stays as it was built.
- **Evidence:** `tools/lib/remote_userinfo.py#test_remote_userinfo`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-98
- **Made-by:** lease-dShippedRelease
- **Origin:** written
