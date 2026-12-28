# DEPL-dShippedRelease-111 deviation 999 — the forged field's close is asked in the case's own process

**Serves:** deviation DEPL-dShippedRelease-111

- **Departs from:** `DEPL-dShippedRelease-111@rev-3` [2 S4, 6 AC2]
- **Hand-off:** spec-to-code
- **Before:** A field set by hand to a report of an earlier landing makes the driver's --deploy close exit 3 and print forged, landing.
- **After:** The case asks deploy_items.py close in its own process, which is what the driver's --deploy close runs ahead of landing the transition, and reads the same exit and line.
- **Cause:** builder discovery
- **Reason:** This fixture asks an item the driver passes whole to deploy_items.py through the driver once in a case, and core-routes has asked the close that way already. Each further call through the driver is a tree of processes that every full bar pays for.
- **Evidence:** `tools/loop/deploy_fixture.py#check_review_report`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-111
- **Made-by:** lease-dShippedRelease
- **Origin:** written
