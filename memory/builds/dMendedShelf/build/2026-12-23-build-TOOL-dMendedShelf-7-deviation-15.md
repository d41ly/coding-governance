# TOOL-dMendedShelf-7 deviation 15 — the filed ask's backlog file is outside the files-touched estimate

**Serves:** deviation TOOL-dMendedShelf-7

- **Departs from:** `TOOL-dMendedShelf-7@rev-2` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** section 4 Files touched lists tools/playbook/pins.py and tools/playbook/render_playbook.py only
- **After:** the pass also writes memory/builds/dMendedShelf/BACKLOG.md, through gov_record.py new ask, as S2 and section 4 The bound ask require
- **Cause:** builder discovery
- **Reason:** S2 files the ask through the records door, which writes the build's own BACKLOG.md, and AC2 greps that file; the estimate names neither
- **Evidence:** tools/memory-tree/gov_record.py#write_new_ask
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-7
- **Made-by:** lease-dMendedShelf
- **Origin:** written
