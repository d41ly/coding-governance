# TOOL-aScopedCheck-1 deviation 2 — one function narrows a keyed list to the named files, and the inventory does not name it

**Serves:** deviation TOOL-aScopedCheck-1

- **Departs from:** TOOL-aScopedCheck-1@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the inventory names one new function, resolve_named_files
- **After:** derive_named_rows in positional.py stands beside it
- **Cause:** builder discovery
- **Reason:** three readers keep the rows of a keyed list whose path is named, the reference list, the producer list and the facts list, and one helper holds the rule once
- **Evidence:** tools/playbook/positional.py#derive_named_rows
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aScopedCheck under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aScopedCheck-1
- **Made-by:** owner
- **Origin:** written
