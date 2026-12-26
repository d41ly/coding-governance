# DEPL-dShippedRelease-23 deviation 808 — Files touched leaves out the shared register read, the two suites and the legacy list

**Serves:** deviation DEPL-dShippedRelease-23

- **Departs from:** `DEPL-dShippedRelease-23@rev-4` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the list names no `tools/roles/check_roles.py`, no suite, no `tools/playbook/README.md`, no `memory/project/instructions-legacy.txt` and no `tools/roles/instructions.toml`
- **After:** those move too, the suites being `tools/roles/adopt-roles.test.sh` and `tools/playbook/adopt-playbook.sh`: the roster reads the layer rows through `read_register_field`, which gains a row filter, two landed arms that walked every role file are corrected, the arms section 7 declares are written, the new agent file takes its legacy row with a widen record, and the orientation unit the `deploy` entry names gains the role in its scope; the line `.claude/agents/gov-deployer.md` in `tools/policy/guarded-paths.txt` is not written and stays owed
- **Cause:** builder discovery
- **Reason:** section 7 declares arms in both suites; arms 8 and 57 of the roles suite count or list every role; the instruction render gate reds an agent file the legacy list does not hold; the policy guard refuses the guarded list to an agent's commit off the run's own branch, so the pass tree could not commit that line
- **Evidence:** `tools/roles/check_roles.py#read_register_field` and `tools/playbook/instruction_units.py#check_legacy`, and `tools/loop/guard.py#check_staged`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-23
- **Made-by:** lease-dShippedRelease
- **Origin:** written
