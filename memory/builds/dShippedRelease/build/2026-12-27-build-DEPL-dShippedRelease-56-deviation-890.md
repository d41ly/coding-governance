# DEPL-dShippedRelease-56 deviation 890 — the lander makes the post-merge log before the bar it starts

**Serves:** deviation DEPL-dShippedRelease-56

- **Departs from:** `DEPL-dShippedRelease-56@rev-4` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** No file of the lander is named.
- **After:** `run_post_merge` creates the bar's log itself, so `--post-merge` finds it whenever the background job opens it.
- **Cause:** builder discovery
- **Reason:** `cmd_post_merge` looks for the log as soon as the job is started. On a loaded node the job had not opened it yet, the lander exited 1 over a bar it had started, and `--deploy core` answered `not started`: the case `core-undeclared` missed so beside other cases, and this unit overlaps more of them.
- **Evidence:** `tools/push-main.sh#run_post_merge` and `tools/push-main.sh#cmd_post_merge`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-56
- **Made-by:** lease-dShippedRelease
- **Origin:** written
