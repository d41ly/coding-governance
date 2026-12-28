# DEPL-dShippedRelease-5 deviation 1068 — the sweep runs a raised release-hold outcome again, and a wake that did not get done

**Serves:** deviation DEPL-dShippedRelease-5

- **Departs from:** `DEPL-dShippedRelease-5@rev-6` [2 S2, 3 sixth bullet, 4 Evidence]
- **Hand-off:** spec-to-code
- **Before:** Section 3 leaves the sweep of waits.py as it is, and S2 adds rows alone.
- **After:** An outcome marked again is run by each later sweep for as long as its wait reads raised, and a wake that answers False has its lease released with no tombstone, so the next sweep runs it. Only the two kinds of this unit use either.
- **Cause:** builder discovery
- **Reason:** The sweep writes raised before it runs the outcome and lands the wake's lease whatever the wake said. A node that died, or a remote that went away, in between left a wait nothing would ever end, and so a build that never closes.
- **Evidence:** `tools/runtime/waits.py#sweep_waits`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-5
- **Made-by:** lease-dShippedRelease
- **Origin:** written
