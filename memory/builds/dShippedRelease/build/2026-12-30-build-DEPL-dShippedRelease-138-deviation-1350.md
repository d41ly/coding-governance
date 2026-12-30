# DEPL-dShippedRelease-138 deviation 1350 — a clean record stays where only the write of the field failed

**Serves:** deviation DEPL-dShippedRelease-138

- **Departs from:** `DEPL-dShippedRelease-138@rev-12` [2 S40 and 6 AC28]
- **Hand-off:** spec-to-code
- **Before:** A dispose failure leaves no record behind and exits with that failure.
- **After:** A disposal that raises takes the record away. One that answers 2 since the write of the field failed leaves it, and a second run disposes that one and writes no other.
- **Cause:** builder discovery
- **Reason:** SUPERSEDED by DEPL-dShippedRelease-114, deviation 1008. The findings are filed by then, and the record is what the next run needs.
- **Evidence:** `tools/loop/deploy_items.py#write_landing_report`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-138
- **Made-by:** lease-dShippedRelease
- **Origin:** written
