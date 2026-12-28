# DEPL-dShippedRelease-83 deviation 965 — read_landing_report takes the commit it reads the report in

**Serves:** deviation DEPL-dShippedRelease-83

- **Departs from:** `DEPL-dShippedRelease-83@rev-6` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** S1 is read_landing_report(slug, value, root), and the blob is the one at the advertised tip.
- **After:** It is read_landing_report(slug, value, root, rev=None). With no rev it reads the advertised tip, and the records landing passes its own HEAD. It answers the count, the path and the text, or None, and check_review_field names the term.
- **Cause:** builder discovery
- **Reason:** The landing that brings a report asks the same term before its push, when no tip holds the report. Read at the tip alone, that landing would wait for itself.
- **Evidence:** `tools/loop/deploy_items.py#read_landing_report`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-83
- **Made-by:** lease-dShippedRelease
- **Origin:** written
