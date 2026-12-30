# DEPL-dShippedRelease-106 deviation 1311 — the records test reads what HEAD adds, not the difference of two tips

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S29, S30, S55, 6 AC14]
- **Hand-off:** spec-to-code
- **Before:** The tree read is `git diff --no-renames --name-only <advertised tip> HEAD`.
- **After:** It is taken from the commit HEAD left the default branch at, `<tip>...HEAD`. Where HEAD is a merge onto the tip the two are one. A landing whose prepared merge minted a version or regenerated another file is no landing of records and waits its turn. The index is `LIVE.md` under the memory root the conf names.
- **Cause:** builder discovery
- **Reason:** Asked before the merge is made, over a branch that moved, the plain difference names every file the branch gained and calls records something else.
- **Evidence:** `tools/loop/deploy_items.py#read_added_paths`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
