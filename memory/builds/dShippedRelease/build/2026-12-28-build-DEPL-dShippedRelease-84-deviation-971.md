# DEPL-dShippedRelease-84 deviation 971 — a report's path has to end in .md

**Serves:** deviation DEPL-dShippedRelease-84

- **Departs from:** `DEPL-dShippedRelease-84@rev-4` [4 The read]
- **Hand-off:** spec-to-code
- **Before:** The path term asks that the path sits directly under the build's reviews folder and that its blob is on the advertised tip.
- **After:** test_report_path also asks for the ending .md, at the close and in dispose-landing. check_review_values reads four other endings beside the ones it had.
- **Cause:** builder discovery
- **Reason:** The records landing carries only the Markdown files of that folder, so a report of another name was disposed on the node and never reached the default branch, and its close was held for ever.
- **Evidence:** `tools/loop/deploy_items.py#test_report_path`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-84
- **Made-by:** lease-dShippedRelease
- **Origin:** written
