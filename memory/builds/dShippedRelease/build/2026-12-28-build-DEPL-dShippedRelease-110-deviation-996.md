# DEPL-dShippedRelease-110 deviation 996 — a report that starts at the derived tip is disposed on the node whose record names a later one

**Serves:** deviation DEPL-dShippedRelease-110

- **Departs from:** `DEPL-dShippedRelease-110@rev-4` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** A report whose range differs from the answer of read_pin_range is refused.
- **After:** On the node whose lander recorded the tip, a report that starts at the tip derived from the graph is disposed too, as it was before this unit. Any other start, another end, none and ambiguous are refused by the line S2 names.
- **Cause:** builder discovery
- **Reason:** A node with no record pins its review from the derived tip, which is never the later of the two, so that report read the whole landing. DEPL-dShippedRelease-90 S2 has it pass at the close, and a disposal stricter than the close would refuse an honest report.
- **Evidence:** `tools/loop/deploy_items.py#test_report_names_landing`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-110
- **Made-by:** lease-dShippedRelease
- **Origin:** written
