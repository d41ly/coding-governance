# DEPL-dShippedRelease-69 deviation 911 — a carry-forward close that comes due after its hand-over is not landed yet

**Serves:** deviation DEPL-dShippedRelease-69

- **Departs from:** `DEPL-dShippedRelease-69@rev-6` [1 and 2, S3]
- **Hand-off:** spec-to-code
- **Before:** With S3 a carry-forward run reaches `deploy.close`.
- **After:** It does where the core verdict stood when `deploy.unlease` ran: that item's records landing carries row T3 while the lease is live, and `deploy.close` finds it. Where the close comes due later, `check_unleased` passes and the lander then refuses `--records-after-close`, the lease reading `released`: `records — held`, exit 3, nothing landed, the same command to be asked again.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-68 made each later close land by a mode that admits a terminal lease alone, and widening that mode is DEPL-dShippedRelease-94's.
- **Evidence:** `tools/unattended/unattended.sh#run_wake_landing`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-69
- **Made-by:** owner
- **Origin:** written
