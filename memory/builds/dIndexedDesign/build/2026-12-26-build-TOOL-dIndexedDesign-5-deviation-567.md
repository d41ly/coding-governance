# TOOL-dIndexedDesign-5 deviation 567 — the factory does not run as the runtime kit's experiment act

**Serves:** deviation TOOL-dIndexedDesign-5

- **Departs from:** `TOOL-dIndexedDesign-5@rev-6` [§5 observability]
- **Hand-off:** spec-to-code
- **Before:** Every spawn carries the label of its build, unit and stage, and the spec names no other contract on a label
- **After:** The labels are the spec's, with the arm and the case id after the subject stage's name, and the harness reads no args.done
- **Cause:** builder discovery
- **Reason:** The contract at point.role-harnesses, written for a harness spawning one agent per rerun, asks for one label per variant, level and run and no repeat, which one agent per case cannot give; the main loop's Workflow call is this factory's only caller
- **Evidence:** tools/runtime/act_binding.py#check_experiment_agents
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-5
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
