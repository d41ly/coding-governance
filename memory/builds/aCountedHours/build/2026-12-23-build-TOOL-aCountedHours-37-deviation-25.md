# TOOL-aCountedHours-37 deviation 25 — the pass could not run pass-legs.sh, so its probes drove the new functions over a stub child

**Serves:** deviation TOOL-aCountedHours-37

- **Departs from:** TOOL-aCountedHours-37@rev-1 [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** a probe of the pass runs pass-legs.sh for AC1 to AC6, over a fixture with the real run-gates.sh
- **After:** the probe ran the argument section and the functions of --at, cut from the built file, with a stub child at the checked commit; AC1 to AC6 through the whole script with the real runner are owed to the close
- **Cause:** builder discovery
- **Reason:** the role-gate arm of the scratch guard refuses that script by basename to every role agent, over a scratch fixture too
- **Evidence:** tools/hooks/scratch-guard.js
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-37
- **Made-by:** lease-aCountedHours
- **Origin:** written
