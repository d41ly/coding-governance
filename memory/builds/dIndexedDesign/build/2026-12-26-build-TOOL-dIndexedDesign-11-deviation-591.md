# TOOL-dIndexedDesign-11 deviation 591 — the plain mode notes an orphan too

**Serves:** deviation TOOL-dIndexedDesign-11

- **Departs from:** `TOOL-dIndexedDesign-11@rev-5` [§2 S2]
- **Hand-off:** spec-to-code
- **Before:** with strict empty the reader prints today's notes and one more, set superseded
- **After:** it prints a second new note, set orphan, for a set record whose run has no piece record
- **Cause:** builder discovery
- **Reason:** The states table of §4 gives the orphan a note in the default mode, and S2's count leaves it out; a reader that reds a state in one mode and is silent on it in the other hides it
- **Evidence:** tools/unattended/check-playbook.sh#check_set_records
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-11
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
