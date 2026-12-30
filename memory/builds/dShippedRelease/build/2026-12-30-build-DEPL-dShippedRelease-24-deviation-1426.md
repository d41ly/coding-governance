# DEPL-dShippedRelease-24 deviation 1426 — an exit of 1 with no UNWIRED line reads as guards that were not graded

**Serves:** deviation DEPL-dShippedRelease-24

- **Departs from:** `DEPL-dShippedRelease-24@rev-7` [2 S6 and S7]
- **Hand-off:** spec-to-code
- **Before:** `--check-guards` exits 1 on any `UNWIRED`, and the wiring check counts an exit above one as one `UNWIRED`.
- **After:** The wiring check counts an exit of 1 that printed no `UNWIRED` line the same way. A managed file that parses and is damaged, a group whose hooks are no list or a table row that is no row, makes every guard read `UNWIRED`, and `--install-guards` exits 2 on it with nothing written.
- **Cause:** builder discovery
- **Reason:** The closing review's M6: python exits 1 on a crash as well, so a verb that died was read as clean.
- **Evidence:** `tools/check-wiring.sh#check_guards`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-24
- **Made-by:** lease-dShippedRelease
- **Origin:** written
