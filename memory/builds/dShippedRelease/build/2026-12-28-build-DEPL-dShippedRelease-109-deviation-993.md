# DEPL-dShippedRelease-109 deviation 993 — the compare keeps the two answers of two nodes, and unpinned where a node cannot tell

**Serves:** deviation DEPL-dShippedRelease-109

- **Departs from:** `DEPL-dShippedRelease-109@rev-6` [2 S3, 2 S4]
- **Hand-off:** spec-to-code
- **Before:** The term is true when the stated base is a prefix of the pin's one base, and forged, landing where it differs.
- **After:** read_pin_range answers the pin's base and its base-source. On the node whose lander recorded the tip the derived tip passes too, and a node that derives its tip answers unpinned for a report that starts past it. Over one stated range each answer is the one DEPL-dShippedRelease-90 gave.
- **Cause:** builder discovery
- **Reason:** Item 10 of the brief. Two nodes can pin one landing from two bases, so a compare with one of them calls an honest report of the other node forged.
- **Evidence:** `tools/loop/deploy_items.py#test_report_names_landing`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-109
- **Made-by:** lease-dShippedRelease
- **Origin:** written
