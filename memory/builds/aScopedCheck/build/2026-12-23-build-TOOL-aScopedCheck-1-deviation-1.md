# TOOL-aScopedCheck-1 deviation 1 — a run over named files also lifts git grep's ignore rules, since --untracked alone passes over a tracked file that an ignore rule matches

**Serves:** deviation TOOL-aScopedCheck-1

- **Departs from:** TOOL-aScopedCheck-1@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** git grep over the named files with --untracked
- **After:** git grep over the named files with --untracked and --no-exclude-standard
- **Cause:** builder discovery
- **Reason:** git grep with --untracked walks the folder under the ignore rules and drops a tracked file they match, so naming such a file read as clean, the fault this unit closes; the resolver has already refused an ignored file git does not track
- **Evidence:** tools/playbook/positional.py#NAMED_FLAGS
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aScopedCheck under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aScopedCheck-1
- **Made-by:** owner
- **Origin:** written
