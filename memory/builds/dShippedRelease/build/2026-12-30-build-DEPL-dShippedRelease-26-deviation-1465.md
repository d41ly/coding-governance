# DEPL-dShippedRelease-26 deviation 1465 — a kit's policies list is graded the other way too

**Serves:** deviation DEPL-dShippedRelease-26

- **Departs from:** `DEPL-dShippedRelease-10@rev-11` [3 Non-goals (OUT)]
- **Hand-off:** spec-to-code
- **Before:** A reverse join of `records` and `policies` is out: the gate grades that each name resolves, and not that a kit lists every key it reads.
- **After:** The arm `policies` reds a catalogue key that code of a kit quotes whole and its `policies` leaves out. A key of one word is passed over, and `records` keeps one direction.
- **Cause:** builder discovery
- **Reason:** The closing review, area C, L1, found one key read and undeclared, and its skeptic asked for the check with no condition.
- **Evidence:** `tools/playbook/kit_factory.py#check_read_policies`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-26
- **Made-by:** lease-dShippedRelease
- **Origin:** written
