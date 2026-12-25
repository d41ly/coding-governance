# TOOL-dMendedShelf-9 deviation 19 — the pass writes the build's backlog and the unit's acceptance ledger, outside the files-touched estimate

**Serves:** deviation TOOL-dMendedShelf-9

- **Departs from:** `TOOL-dMendedShelf-9@rev-2` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** section 4 Files touched lists tools/roles/adopt-roles.test.sh and, where F1 finds the render at fault, tools/roles/handoff.py with tools/roles/roles_lib.py
- **After:** the pass writes tools/roles/adopt-roles.test.sh, memory/builds/dMendedShelf/BACKLOG.md through gov_record.py new ask, and the acceptance ledger record S2 and AC2 name
- **Cause:** builder discovery
- **Reason:** S3 files the ask through the records door, which writes a build BACKLOG.md, and S2 and AC2 record the probe values in the ledger; the estimate names neither
- **Evidence:** tools/memory-tree/gov_record.py#write_new_ask
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-9
- **Made-by:** lease-dMendedShelf
- **Origin:** written
