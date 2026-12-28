# DEPL-dShippedRelease-30 deviation 1084 — a draw takes no lease that is not over, and writes only on the hold it counted over

**Serves:** deviation DEPL-dShippedRelease-30

- **Departs from:** `DEPL-dShippedRelease-30@rev-5` [2 S2 and S4, 4 The draw]
- **Hand-off:** spec-to-code
- **Before:** S2 takes the lease verb's acts as they stand: `--for draw` over a tombstone, then `--lease draw` with its row.
- **After:** The driver's `--for draw` refuses `live-holder` on the caller's own live or paused lease and on a released one, is never queued, and runs no overlap probe. `--lease draw` takes `--after <tip>`, refused `epoch-fence` on any other tip, and the draw always hands it the hold it counted the budget over. A default-branch tip this clone lacks is fetched once.
- **Cause:** builder discovery
- **Reason:** As the verb stood, a draw by the session that still held its root's live lease wrote `held` over it, and one over a released lease took a hold that no draw could end. Two draws of one session share a hold, so a row counted before another landed could be written after it.
- **Evidence:** `tools/unattended/unattended.sh#check_claim_writable`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-30
- **Made-by:** lease-dShippedRelease
- **Origin:** written
