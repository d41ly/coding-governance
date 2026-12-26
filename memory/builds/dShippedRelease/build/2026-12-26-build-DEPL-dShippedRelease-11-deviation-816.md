# DEPL-dShippedRelease-11 deviation 816 — a landed file setting deps.landing to a refused value is refused after a valid one too

**Serves:** deviation DEPL-dShippedRelease-11

- **Departs from:** `DEPL-dShippedRelease-11@rev-4` [6, AC12]
- **Hand-off:** spec-to-code
- **Before:** `read_policy_value`, over the policy kit's `resolve`, raises on a committed `deps.landing = "loose"`.
- **After:** it raises where `resolve` does, and also where `resolve` answers `last-valid` and the landed file's problem names the key asked.
- **Cause:** builder discovery
- **Reason:** `resolve` answers the last valid revision under the default `policy-file.on-invalid`, so a refused value committed over a valid file would grade as that revision's value and the verb would not exit 2.
- **Evidence:** `tools/policy/policy.py#read_last_valid_value`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-11
- **Made-by:** lease-dShippedRelease
- **Origin:** written
