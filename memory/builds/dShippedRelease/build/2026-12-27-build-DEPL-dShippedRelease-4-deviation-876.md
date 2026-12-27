# DEPL-dShippedRelease-4 deviation 876 — the mail records of a build are found again when its close is run twice

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [2, S8]
- **Hand-off:** spec-to-code
- **Before:** S8 copies each message by the landed `loop_transition.py mail-records` and has every item idempotent.
- **After:** `write_undisposed_records` reads a record's fields as the factory writes them, as list items, so a message that has its copy gets no second one.
- **Cause:** builder discovery
- **Reason:** The landed reader looked for the bare field, which no record carries, so it found no copy and each re-run copied every message again.
- **Evidence:** `tools/loop/loop_transition.py#write_undisposed_records`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
