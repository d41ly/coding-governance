# DEPL-dShippedRelease-138 deviation 1349 — a door that is dead and a pin that refuses keep the words they have

**Serves:** deviation DEPL-dShippedRelease-138

- **Departs from:** `DEPL-dShippedRelease-138@rev-12` [2 S34 and S35, 6 AC22 and AC23]
- **Hand-off:** spec-to-code
- **Before:** Each spawn is bounded at thirty seconds, ReportReadDead is raised, the disposal prints facts unreadable, pin refused or dead probe on a dispose line, and the term holds, exit 3.
- **After:** Each spawn is bounded by WAIT_BOUND_S. A dead read raises ValueError, and the disposal and the close print dead probe with why, exit 2, and call nothing forged. On a refused pin the disposal prints the class and why of the pin, exit 2, and the close holds on pin refused. With no kit there is one answer on every road now, no workflows kit.
- **Cause:** builder discovery
- **Reason:** SUPERSEDED by DEPL-dShippedRelease-109, deviation 994, and DEPL-dShippedRelease-131, deviation 1338. A read that is dead is no hold, since a hold waits for something. The pin may ask the remote, whose own bound is longer than thirty seconds.
- **Evidence:** `tools/loop/deploy_items.py#read_pin_range`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-138
- **Made-by:** lease-dShippedRelease
- **Origin:** written
