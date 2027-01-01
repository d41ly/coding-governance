# TOOL-dIndexedDesign-42 deviation 623 — the join S2 asks for landed with unit 8

**Serves:** deviation TOOL-dIndexedDesign-42

- **Departs from:** `TOOL-dIndexedDesign-42@rev-3` [§2 S2]
- **Hand-off:** spec-to-code
- **Before:** the join is this unit's to write: a fork record keyed by its Serves unit and its Fork field, two records keyed alike a finding naming both
- **After:** the pass changes no line of the join, which TOOL-dIndexedDesign-8 landed so keyed, and states the key in the docstring of check_fork_records
- **Cause:** builder discovery
- **Reason:** the landed code already keys its table by the Serves unit and the Fork field and names both records of one key, and this pass's probes of AC1 and AC2 read it so
- **Evidence:** tools/memory-tree/design_lib.py#check_fork_records
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-42
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
