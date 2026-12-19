# DEPL-dBlankedReceipt-6 deviation 13 — the section 6 harness exports the base engine under a POSIX spelling, since tar refuses a drive-letter TEMP

**Serves:** deviation DEPL-dBlankedReceipt-6

- **Departs from:** `DEPL-dBlankedReceipt-6@rev-1` [§6]
- **Hand-off:** spec-to-code
- **Before:** the harness exports the base engine with tar -x -C "$TEMP/dbr6base" and writes its script to $TEMP/dbr6-lk.sh
- **After:** the same commands with the root spelled as a POSIX path to the run scratchpad in place of $TEMP; the script text is unchanged
- **Cause:** builder discovery
- **Reason:** on this node TEMP is D:\tmp, and with a drive-letter TEMP the tar step exits 2 with Cannot open, so no base engine is exported and AC3 prints its setup line and no verdict; the run also confines temporary files to its scratchpad
- **Evidence:** memory/builds/dBlankedReceipt/spec/2026-12-19-spec-DEPL-dBlankedReceipt-6.md@c68c64c1f641:258
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-6
- **Made-by:** owner
- **Origin:** written
