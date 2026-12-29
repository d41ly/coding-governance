# DEPL-dShippedRelease-16 deviation 1146 — the adopters record gains its order field

**Serves:** deviation DEPL-dShippedRelease-16

- **Departs from:** `DEPL-dShippedRelease-16@rev-4` [2 Scope S10]
- **Hand-off:** spec-to-code
- **Before:** The order is the order field of gov's adopters record, as if the record had one.
- **After:** RECORD_FIELDS of adopter_reading.py and the adopters row of record-kinds.toml gain order, the reading keeps what a failed offer recorded of itself, and write_adopter_item takes the kind, the options and the program it speaks for.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-7 built the record without the field.
- **Evidence:** `tools/govkit/adopter_reading.py#RECORD_FIELDS`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-16
- **Made-by:** lease-dShippedRelease
- **Origin:** written
