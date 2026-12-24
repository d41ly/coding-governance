# TOOL-dSteadyBar-1 deviation 2 — the changed selection starts govkit as a child, which still writes bytecode after the start fingerprint

**Serves:** deviation TOOL-dSteadyBar-1

- **Departs from:** `TOOL-dSteadyBar-1@rev-1` [1. Goal; 3. Non-goals]
- **Hand-off:** spec-to-code
- **Before:** the runner's other inline programs are out of scope because they import the standard library alone, so with four spawns on -B the runner no longer moves the tree it grades
- **After:** the four spawns take -B as specced; the selection program of GATE_SELFTESTS=changed still starts govkit.py shipped with no -B, so in a tree that holds govkit and does not ignore __pycache__ that mode still exits 3, and the kit README's sentence that the runner writes no bytecode is too wide for it
- **Cause:** builder discovery
- **Reason:** the import claim holds for the program and not for the child it starts; it was found after the pass commit closed the unit, and the write guard then refuses the one-flag fix, a -B in that subprocess argv
- **Evidence:** tools/run-gates/run-gates.sh@ceb769591f:3519; a probe over section 13's fixture with a govkit stub importing one sibling printed gates TREE MOVED, exit 3, with that sibling's .pyc untracked
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-1
- **Made-by:** lease-dSteadyBar
- **Origin:** written
