# TOOL-aNamedLanding-2 deviation 2 — a first preflight refuses the branch AC3 describes, so AC3 is read on the second one

**Serves:** deviation TOOL-aNamedLanding-2

- **Departs from:** `TOOL-aNamedLanding-2@rev-1` [§6 AC3]
- **Hand-off:** spec-to-code
- **Before:** a run's branch that commits the file naming itself and pushes it passes `--preflight`, which records `refs/heads/land`
- **After:** on a first preflight check 114 refuses that branch, because opening a build writes no such file. The criterion is observed on a run already opened: the branch then commits and pushes the file, and `--preflight` answers with `refs/heads/land` again
- **Cause:** builder discovery
- **Reason:** check 114 is older than this unit and is not one it may change; the anchor is read before it and is the declared branch either way
- **Evidence:** both orders were run over the scratch adopter; `tools/unattended/unattended.sh#observe_anchor`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aNamedLanding-2 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-2
- **Made-by:** owner
- **Origin:** written
