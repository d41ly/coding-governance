# DEPL-dShippedRelease-21 deviation 800 — the departure record of S10 takes the build's next number

**Serves:** deviation DEPL-dShippedRelease-21

- **Departs from:** `DEPL-dShippedRelease-21@rev-5` [S10]
- **Hand-off:** spec-to-code
- **Before:** S10, §4 and AC13 call the departure record deviation 212
- **After:** it is deviation 791, the number `gov_record.py new deviation` gives, and AC13 is read over that file
- **Cause:** builder discovery
- **Reason:** the door numbers a record after the build's highest, and this build's deviations had passed 212 when the pass began
- **Evidence:** `tools/memory-tree/build_records.py#write_new_record`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-21
- **Made-by:** lease-dShippedRelease
- **Origin:** written
