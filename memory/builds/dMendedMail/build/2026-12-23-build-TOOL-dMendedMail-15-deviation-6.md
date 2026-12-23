# TOOL-dMendedMail-15 deviation 6 — the lap fact parts its legs with a middle dot

**Serves:** deviation TOOL-dMendedMail-15

- **Departs from:** `TOOL-dMendedMail-15@rev-2` [4. Design, The lap count]
- **Hand-off:** spec-to-code
- **Before:** `laps --run` prints `laps  fact <state> <n> <run id> · <leg>, <leg>`
- **After:** the legs are parted by ` · `, so the fact reads `<state> <n> <run id> · <leg> · <leg>`
- **Cause:** builder discovery
- **Reason:** a leg's name may hold a comma and a space, so a fact parted by them reads back as more legs than the lap had, and one ask would be filed per piece. The risk is additive, since the fact is new and this unit holds both its writer and its reader.
- **Evidence:** `tools/run-gates/verdict_flow.py`, whose `laps` fixture names its spent leg `suite (keys, not a scalar)`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedMail under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedMail-15
- **Made-by:** owner
- **Origin:** written
