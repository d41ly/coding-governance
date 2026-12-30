# DEPL-dShippedRelease-145 deviation 1285 — an entry is accepted only where the mint exited 0, and the other lines read refused

**Serves:** deviation DEPL-dShippedRelease-145

- **Departs from:** `DEPL-dShippedRelease-145@rev-4` [2 S3, 2 S5]
- **Hand-off:** spec-to-code
- **Before:** The case prints `<eid> · accepted` for each entry whose raise printed, then the count.
- **After:** It prints that where the raise printed and `mint` exited 0. Where `mint` ended otherwise each entry reads `refused`, and the count says that none was accepted beside how many the break could reach. The row on the exit misses on a `FAILED` line too, whatever the exit.
- **Cause:** builder discovery
- **Reason:** `mint` prints every raise of a round before the first regenerate, so over the break of section 7 each entry would read `accepted` in a run that lands nothing.
- **Evidence:** tools/govkit/matrix.py#check_mint_population
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-145
- **Made-by:** lease-dShippedRelease
- **Origin:** written
