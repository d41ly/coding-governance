# DEPL-dShippedRelease-78 deviation 1297 — a landing record that is refused is left out of the notes with a line

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S63, 6 AC53]
- **Hand-off:** spec-to-code
- **Before:** The cut refuses on a `refused` record.
- **After:** It leaves the record out and says so, as DEPL-dShippedRelease-3 built it. The tip is fetched first, a failed push leaves no local tag and the witness is the remote's, as the item asks.
- **Cause:** builder discovery
- **Reason:** Any push grant can write such a record, so a refusal would let anybody stop every release.
- **Evidence:** `tools/govkit/kit_release.py#read_landing_record`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
