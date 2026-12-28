# TOOL-dIndexedDesign-38 deviation 630 — a fact fork with no FACT-QUESTION prefix is a finding too

**Serves:** deviation TOOL-dIndexedDesign-38

- **Departs from:** `TOOL-dIndexedDesign-38@rev-8` [§2 S29]
- **Hand-off:** spec-to-code
- **Before:** the join reds an item carrying FACT-QUESTION whose record is not of class fact
- **After:** it reds either mismatch: a FACT-QUESTION recorded as no fact, and a record of class fact whose item carries no prefix; the decompose fixture writes the prefix on each fact it plants
- **Cause:** builder discovery
- **Reason:** AC22 plants a preference fork recorded fact and wants a finding, which the one direction S29 states would admit
- **Evidence:** tools/memory-tree/design_lib.py#check_fork_records
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-38
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
