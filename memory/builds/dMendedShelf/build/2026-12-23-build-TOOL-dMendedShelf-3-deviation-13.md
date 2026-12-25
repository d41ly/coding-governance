# TOOL-dMendedShelf-3 deviation 13 — the AC13 block makes its kit directory on line 631, not the cited 632

**Serves:** deviation TOOL-dMendedShelf-3

- **Departs from:** `TOOL-dMendedShelf-3@rev-2` [4. Design, The fixes known before the probe]
- **Hand-off:** spec-to-code
- **Before:** S1 adds ${KIT_REL:-.} to the block's mkdir -p, as the AC13 block at line 632 does
- **After:** the AC7 block makes the kit directory in its own mkdir -p before the copy, as the AC13 block does on line 631, whose line 632 is the copy itself
- **Cause:** builder discovery
- **Reason:** at blob 2a29cd79 the AC13 block's mkdir -p is line 631 and line 632 holds its cp of settings-merge.py, so the cited line names the copy, not the directory it follows
- **Evidence:** tools/check-wiring.test.sh@2a29cd79:631
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-3
- **Made-by:** lease-dMendedShelf
- **Origin:** written
