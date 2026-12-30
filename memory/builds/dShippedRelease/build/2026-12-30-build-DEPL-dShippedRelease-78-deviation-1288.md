# DEPL-dShippedRelease-78 deviation 1288 — an environment whose name holds a dot is read by a quoted key and is not refused

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S24, 6 AC16]
- **Hand-off:** spec-to-code
- **Before:** `check_environment_name` refuses a dotted name, naming the rule.
- **After:** A dotted name is taken, and each of its keys is read with the name quoted, by the release program and by the compose engine, as DEPL-dShippedRelease-15 and DEPL-dShippedRelease-6 built it. The case `environments` holds that such a key is read.
- **Cause:** builder discovery
- **Reason:** The refusal was owed because every read of such a name ended as no catalogue key. That read answers now, so a refusal would only take a name away.
- **Evidence:** `tools/integrations/release.py#read_environment_value`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
