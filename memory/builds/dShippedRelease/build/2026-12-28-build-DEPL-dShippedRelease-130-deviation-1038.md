# DEPL-dShippedRelease-130 deviation 1038 — the clean record is written by the same renderer and the same road

**Serves:** deviation DEPL-dShippedRelease-130

- **Departs from:** `DEPL-dShippedRelease-130@rev-4` [3 Non-goals]
- **Hand-off:** spec-to-code
- **Before:** Section 3 leaves write_clean_record calling this function to the minors batch.
- **After:** render_clean_record calls render_landing_record, and both verbs share read_undisposed_landing, read_landing_units and write_landing_report. The bytes of a clean record are as they were.
- **Cause:** builder discovery
- **Reason:** The build brief asks for one renderer of the opening behind both verbs. DEPL-dShippedRelease-113 is on this branch already, so a second copy would have landed beside the first.
- **Evidence:** `tools/loop/deploy_items.py#render_clean_record`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-130
- **Made-by:** lease-dShippedRelease
- **Origin:** written
