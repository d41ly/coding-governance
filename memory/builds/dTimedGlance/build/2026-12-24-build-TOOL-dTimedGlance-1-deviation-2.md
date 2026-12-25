# TOOL-dTimedGlance-1 deviation 2 — the steady stub reads the live table from ps -e when ps -ef dies of a signal three times

**Serves:** deviation TOOL-dTimedGlance-1

- **Departs from:** `TOOL-dTimedGlance-1@rev-1` [4. Design, the arms, and the table probe]
- **Hand-off:** spec-to-code
- **Before:** ps-steady is the real ps, run again up to three times when a signal ended it, and exits with the last code
- **After:** after three deaths by signal of ps -ef it prints the PID and PPID columns of ps -e and exits 0; any other call is as the spec has it
- **Cause:** builder discovery
- **Reason:** the MSYS ps -ef here aborts with exit 134 on every try for seconds at a time while ps -e answers, so three tries still red four steady cases; over a ps whose -ef always aborts the spec's stub reds those four and this one none (PINNED, 2026-12-24)
- **Evidence:** `tools/run-gates/run-gates.evidence.test.sh#check_alive`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dTimedGlance under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dTimedGlance-1
- **Made-by:** owner
- **Origin:** written
