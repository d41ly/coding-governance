# DEPL-dShippedRelease-13 deviation 864 — the lander's post-merge start asked for by name runs under ci too

**Serves:** deviation DEPL-dShippedRelease-13

- **Departs from:** `DEPL-dShippedRelease-13@rev-6` [2, S4]
- **Hand-off:** spec-to-code
- **Before:** S4's start takes an `undeclared` argument, and S6 runs the same start on a tree that declares `ci`.
- **After:** With `undeclared` given, `run_post_merge` starts under no value, `ci` and `local`. A value outside those still starts nothing, and the call exits 1. The flag installs no exit trap and needs no trusted hooks path, as the read-only flags.
- **Cause:** builder discovery
- **Reason:** S6 needs a local run for a claimed green and for a missing backend, both on a tree that declares `ci`. The verb has read the key by then.
- **Evidence:** `tools/push-main.sh#run_post_merge`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-13
- **Made-by:** lease-dShippedRelease
- **Origin:** written
