# DEPL-dShippedRelease-22 deviation 1262 — the target is graded with the header

**Serves:** deviation DEPL-dShippedRelease-22

- **Departs from:** `DEPL-dShippedRelease-22@rev-9` [2 Scope, S3 and S4]
- **Hand-off:** spec-to-code
- **Before:** tracker_mirror.py probe refuses a target it does not know.
- **After:** check_adapter_header grades target against TRACKER_TARGETS, `new` takes --target, and both verbs read the row through it.
- **Cause:** builder discovery
- **Reason:** One check then answers the leg, the factory, sync and probe. A check in the program alone would leave a planted target green on the bar.
- **Evidence:** `tools/integrations/adapters.py#check_adapter_header`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-22
- **Made-by:** lease-dShippedRelease
- **Origin:** written
