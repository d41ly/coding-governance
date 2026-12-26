# DEPL-dShippedRelease-1 deviation 832 — the lander records the gate run id the landing record copies

**Serves:** deviation DEPL-dShippedRelease-1

- **Departs from:** `DEPL-dShippedRelease-1@rev-8` [2, S2]
- **Hand-off:** spec-to-code
- **Before:** `pre-push` holds the gate run id, taken from `read_landing_outcome`, whose record holds none.
- **After:** The lander's outcome record gains a `run` line, the run id the pre-push hook's allow record names, and `pre-push` copies it.
- **Cause:** builder discovery
- **Reason:** The lander read that allow record and dropped its second column, so no reader of the outcome record could name the run.
- **Evidence:** `tools/push-main.sh#write_landing_outcome`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-1
- **Made-by:** lease-dShippedRelease
- **Origin:** written
