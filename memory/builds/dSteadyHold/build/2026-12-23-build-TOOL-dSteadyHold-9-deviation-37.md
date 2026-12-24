# TOOL-dSteadyHold-9 deviation 37 — AC3's stub prints three WRONG lines, and a rowless census no longer refuses the write

**Serves:** deviation TOOL-dSteadyHold-9

- **Departs from:** `TOOL-dSteadyHold-9@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** with mirror --write refused by a census copy holding no row, branch-green prints one WRONG line
- **After:** with the write stubbed to write nothing it prints three, the render, the mirror staged and the empty index, and the next case runs
- **Cause:** builder discovery
- **Reason:** the two checks before the index check read the same missing mirror, and a rowless census falls back to the last valid revision
- **Evidence:** tools/policy/check_policy.py#run_guard_case
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-9
- **Made-by:** lease-dSteadyHold
- **Origin:** written
