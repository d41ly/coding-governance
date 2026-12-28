# TOOL-dIndexedDesign-16 deviation 725 — the F5 mark is re-wrapped so the departures instrument reads it

**Serves:** deviation TOOL-dIndexedDesign-16

- **Departs from:** `TOOL-dIndexedDesign-16@rev-11` [§8 F5]
- **Hand-off:** spec-to-code
- **Before:** the widens and relaxes values of the F5 mark break across two lines, so the instrument reads the separator into the first value
- **After:** both values stand on one line, their words unchanged
- **Cause:** builder discovery
- **Reason:** the departures report read the value as none and a separator, joined it to no record, and counted a finding
- **Evidence:** `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py#render_mark_entry`
- **Risk:** editorial
- **Approver:** author, the unattended run of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-16
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
