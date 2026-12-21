# TOOL-dLeanLanding-5 deviation 10 — h9b's run_h9b holds ROOT local, which shard 8 alone never sets

**Serves:** deviation TOOL-dLeanLanding-5

- **Departs from:** `TOOL-dLeanLanding-5@rev-1` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** At the base, AC1 and AC2 are green over the shipped driver, and the S1 change to h9b is two FAKE_LISTING modes, the loop, its case and the unset line.
- **After:** run_h9b also declares ROOT="$h9b_dir" local, because run_bounded passes $ROOT and under --shard 8/8 alone no line before h9b sets it, so every generator start fails as a DEAD PROBE; with it the four modes read as the spec states.
- **Cause:** builder discovery
- **Reason:** ROOT is set only by load_driver_conf, in a subshell per driver call, and by suite lines inside regions 5 and 7 and later in region 8; a direct probe sourcing the driver under set -u with ROOT unset printed ROOT: unbound variable from init_bounded and every h9b mode read five DEAD PROBE failure lines, not three, so the arm and its new modes could not observe their branches in the shard the bar runs; the local follows the ac15 arm, which holds ROOT the same way, and adds no assertion.
- **Evidence:** `tools/unattended/unattended.sh@9d466e07:331` init_bounded passes "$ROOT"; `tools/unattended/unattended.test.sh#run_h9b`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dLeanLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLeanLanding-5
- **Made-by:** lease-dLeanLanding
- **Origin:** written
