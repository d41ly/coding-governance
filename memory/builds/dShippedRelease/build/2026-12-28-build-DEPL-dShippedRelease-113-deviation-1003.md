# DEPL-dShippedRelease-113 deviation 1003 — a second run over one landing writes no second record and overwrites none

**Serves:** deviation DEPL-dShippedRelease-113

- **Departs from:** `DEPL-dShippedRelease-113@rev-5` [2 S1 S3]
- **Hand-off:** spec-to-code
- **Before:** S1 names one record path by the day of the write and says nothing of a run that comes after another.
- **After:** A landing disposed already is printed, exit 0. A record of the landing that a run left before its disposal is disposed as it stands, whatever its date. One that says something else is named, exit 2, and never written over. A disposal that raises takes the record written here away.
- **Cause:** builder discovery
- **Reason:** The name carries a date, so a second run past midnight would write a second record of one landing, and a run cut short between the write and the disposal would leave one that nothing disposes. The build brief asks for the file to be written once.
- **Evidence:** `tools/loop/deploy_items.py#write_clean_record`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-113
- **Made-by:** lease-dShippedRelease
- **Origin:** written
