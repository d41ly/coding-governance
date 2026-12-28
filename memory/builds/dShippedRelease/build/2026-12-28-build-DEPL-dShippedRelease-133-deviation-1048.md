# DEPL-dShippedRelease-133 deviation 1048 — each refusal of the reduction ends on the path it read

**Serves:** deviation DEPL-dShippedRelease-133

- **Departs from:** `DEPL-dShippedRelease-133@rev-4` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** S3 prints the two refusals with no path after them, and section 5 says that each refusal prints the path it read.
- **After:** Each line is S3's text, then the path: the one given where the report is outside, the reduced one where this tree does not hold it.
- **Cause:** builder discovery
- **Reason:** The two sentences cannot both hold to the letter. The path is what a person needs to act on, and the text of S3 opens the line unchanged.
- **Evidence:** `tools/loop/deploy_items.py#derive_report_path`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-133
- **Made-by:** lease-dShippedRelease
- **Origin:** written
