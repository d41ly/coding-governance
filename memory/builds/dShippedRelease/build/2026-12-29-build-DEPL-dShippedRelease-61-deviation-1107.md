# DEPL-dShippedRelease-61 deviation 1107 — a value the key does not allow is refused, not passed over

**Serves:** deviation DEPL-dShippedRelease-61

- **Departs from:** `DEPL-dShippedRelease-61@rev-4` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** The variable answers where it holds an allowed value, and otherwise the committed policy is read, so a misspelled value reads as no value.
- **After:** A set value that install.from does not allow is a Refusal, exit 2, naming the variable, the value and the allowed ones. An empty value reads as unset.
- **Cause:** builder discovery
- **Reason:** The brief asks that such a value refuses and names the variable. A harness that misspells it would otherwise be refused under the key's own message, which blames the target.
- **Evidence:** `tools/govkit/govkit.py#read_install_from`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-61
- **Made-by:** lease-dShippedRelease
- **Origin:** written
