# TOOL-dSteadyHold-10 deviation 42 — arm_two_kits needs a commit beside the declared family

**Serves:** deviation TOOL-dSteadyHold-10

- **Departs from:** `TOOL-dSteadyHold-10@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S1 says a FAMILIES line in the fixture's .memory-tree.conf alone turns the read_tree_edges check green, and section 5 counts one conf line
- **After:** arm_two_kits declares FAMILIES and also commits its tree through run_commit before it calls read_tree_edges
- **Cause:** builder discovery
- **Reason:** with a family declared, row_grammar.py --decisions refuses a second time: it reads the decision log's history with git log HEAD, and the fixture held no commit, so git exits 128 with bad revision 'HEAD' and AC1 stays red
- **Evidence:** tools/playbook/instruction_units.py#arm_two_kits
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-10
- **Made-by:** lease-dSteadyHold
- **Origin:** written
