# DEPL-dShippedRelease-178 deviation 1484 — the schema path the spec leaves open is bounded

**Serves:** deviation DEPL-dShippedRelease-178

- **Departs from:** `DEPL-dShippedRelease-178@rev-1` [4 Evidence]
- **Hand-off:** spec-to-code
- **Before:** The register's `schema` value is joined to the root with no bound, so it can name a file outside the tree, and sections 3 and 5 leave that open for another owner.
- **After:** Nothing was built for it here. The fix pass of DEPL-dShippedRelease-24 landed first, and a `schema` value that leaves the tree is refused by name before a file is opened.
- **Cause:** builder discovery
- **Reason:** The spec was read at an earlier commit than the one this pass started from. The report of an offer now ends unread on such a value, by the sentence it already had.
- **Evidence:** `tools/playbook/overlay_rows.py#check_schema_path`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-178
- **Made-by:** lease-dShippedRelease
- **Origin:** written
