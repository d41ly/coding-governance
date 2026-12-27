# DEPL-dShippedRelease-73 deviation 943 — every value no item writes holds as forged, in place of unreadable field

**Serves:** deviation DEPL-dShippedRelease-73

- **Departs from:** `DEPL-dShippedRelease-73@rev-5` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** S3 holds any other reading as forged. Unit 14 built unreadable field for a value outside its two passes, and its checks assert that word.
- **After:** A value outside the two passes, an empty and an absent one among them, reads forged, and unit 14's checks in deploy_fixture.py assert it. pending and unfired keep their own words, as DEPL-dShippedRelease-79 S3 asks, so a landing nobody walked never prints forged.
- **Cause:** builder discovery
- **Reason:** Two words for one hold would leave the reader to tell a value nobody writes from a value that is false, and S3 names one.
- **Evidence:** `tools/loop/deploy_items.py#check_landing_review`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-73
- **Made-by:** lease-dShippedRelease
- **Origin:** written
