# TOOL-dMendedMail-15 deviation 11 — the suites' budget rows move with their new arms

**Serves:** deviation TOOL-dMendedMail-15

- **Departs from:** `TOOL-dMendedMail-15@rev-2` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files-touched list names no budgets file, and section 7 raises the suites' assertion floors alone
- **After:** `tools/run-gates/selftest-budgets.txt` is written too: the `loop termination` row counts the two new plants, and the `push-main self-test` and `unattended driver selftest shard 8/8` rows rise by 1.5 times each new arm's reading alone
- **Cause:** builder discovery
- **Reason:** a suite that gains arms under an unmoved row can be cut as a timeout on a loaded node, the class `budget-row-not-remeasured-after-added-arms`, and the hand-off asks for the plant count to move with the plants. The risk is additive, since each bound rises or stands and each raised row names the proxy it rests on.
- **Evidence:** `tools/run-gates/selftest-budgets.txt`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedMail under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedMail-15
- **Made-by:** owner
- **Origin:** written
