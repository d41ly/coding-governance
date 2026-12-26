# DEPL-dShippedRelease-23 deviation 813 — Files touched leaves out the budget row its plants re-price and the guarded list its agent file joins

**Serves:** deviation DEPL-dShippedRelease-23

- **Departs from:** `DEPL-dShippedRelease-23@rev-4` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the list names neither `tools/run-gates/selftest-budgets.txt` nor `tools/policy/guarded-paths.txt`
- **After:** both move in the fix pass: the `loop item kind` row is priced for 39 plants, and the guarded list gains `.claude/agents/gov-deployer.md` with its `kit.policy` change record, which pays the line deviation 808 left owed; the rest of 808 stands
- **Cause:** builder discovery
- **Reason:** S5 adds three plants to a module whose budget row names its plant count, and an agent file no list line names is unguarded at commit; the change is made on the branch the live run names
- **Evidence:** `tools/loop/loop_items.py#PLANTS` and `tools/policy/guard.py#read_guarded_paths`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-23
- **Made-by:** lease-dShippedRelease
- **Origin:** written
