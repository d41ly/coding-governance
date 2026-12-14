# TOOL-dEarlyRed-7 deviation 7 — help/replay.md shows the replay.py command, which the docs leg reads as UNROWED until a usage row lands

**Serves:** deviation TOOL-dEarlyRed-7

- **Departs from:** `TOOL-dEarlyRed-7@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** S4 has help/replay.md show the command, and the files-touched list names no tools/govkit/usage.toml row for replay.py
- **After:** the page shows both forms in a bash block marked run: no; the [[usage]] row script:{prefix}/unattended/replay.py (shape verb, flags --plan --fixture --base= --commit= --trailer-from= --trailer-to= --body= --map=) and the page anchor carrying its fingerprint are owed by the main loop
- **Cause:** builder discovery
- **Reason:** docs_leg.py reads every fenced bash command and every inline python span and names a tracked entrypoint with no [[usage]] row UNROWED; a text fence would hide the command from the leg, which is routing around it, and usage.toml is outside this pass's declared write set
- **Evidence:** tools/govkit/docs_leg.py@fe1c6faf:532
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-7
- **Made-by:** lease-dEarlyRed
