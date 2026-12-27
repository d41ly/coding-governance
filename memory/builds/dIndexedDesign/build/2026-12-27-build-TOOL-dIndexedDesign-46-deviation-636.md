# TOOL-dIndexedDesign-46 deviation 636 — the opt-in reader no longer reads the run-state file's spec-audit fact

**Serves:** deviation TOOL-dIndexedDesign-46

- **Departs from:** `TOOL-dIndexedDesign-46@rev-6` [§2 S11]
- **Hand-off:** spec-to-code
- **Before:** S11 names four sources and says nothing of a fifth
- **After:** check_spec_audit_declared reads the four alone; the spec-audit fact of RUN.md, which it read since TOOL-dIndexedDesign-16, is no source, and its selftest arm is replaced by one arm per input class
- **Cause:** builder discovery
- **Reason:** the fact stood in for the project default, which is now read itself, and F1 of the spec ruled the pinned value out
- **Evidence:** tools/memory-tree/gen_build_index.py#check_spec_audit_declared
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-46
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
