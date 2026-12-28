# DEPL-dShippedRelease-90 deviation 981 — a node that cannot tell the landing's range says unpinned, never forged

**Serves:** deviation DEPL-dShippedRelease-90

- **Departs from:** `DEPL-dShippedRelease-90@rev-4` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** The term is true where the range equals the pin's base, and forged, landing where it does not. Nothing is said of two nodes whose pins differ.
- **After:** The recorded tip passes on the node that holds the record, and so does the derived one, which is never the later. A node that derives its tip answers unpinned and why for a report that starts past it, and one that derives none answers so for every report that ends on the landed sha. The close is held, exit 3, and dispose-landing refuses, exit 2.
- **Cause:** builder discovery
- **Reason:** Item 9 of the brief: an honest report of the first node must not read as forged on the second. That node cannot tell the recorded tip from a start inside the landing, so it gives no answer, and the close is asked on the node that can.
- **Evidence:** `tools/loop/deploy_items.py#test_report_names_landing`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-90
- **Made-by:** lease-dShippedRelease
- **Origin:** written
