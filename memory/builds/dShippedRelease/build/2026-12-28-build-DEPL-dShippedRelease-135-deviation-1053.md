# DEPL-dShippedRelease-135 deviation 1053 — the keys a record is written from keep their test, and the note is read ahead of the round

**Serves:** deviation DEPL-dShippedRelease-135

- **Departs from:** `DEPL-dShippedRelease-135@rev-4` [2 S1 S2]
- **Hand-off:** spec-to-code
- **Before:** S1 names the three keys of unit 113 S1 and the keys it adds, and S2 names the first key that failed. Neither says when round and appendix are read, whose test unit 113 S4 holds.
- **After:** The keys are read in the order of the table of section 4: report, exit, pending, confirmed, unverified, uncertain, note, shape, round, appendix. The kind and the range of round and appendix are tested as before. The note was read after the round until now.
- **Cause:** builder discovery
- **Reason:** The table is the one place that lists every key, and a key that says the review is no clean one is worth more to a reader than one the record is only written from.
- **Evidence:** `tools/loop/deploy_items.py#CLEAN_RETURN`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-135
- **Made-by:** lease-dShippedRelease
- **Origin:** written
