# TOOL-dEarlyRed-2 deviation 1 — the playbook render re-stamps .governance/instructions.lock, a path the files-touched list omits

**Serves:** deviation TOOL-dEarlyRed-2

- **Departs from:** `TOOL-dEarlyRed-2@rev-2` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the two role files, the suite, the two agent types and AGENTS.md, and no lock file
- **After:** the AGENTS.md re-render by render_playbook.py --render-scope charter also rewrote the AGENTS.md row blob of .governance/instructions.lock, committed beside it
- **Cause:** builder discovery
- **Reason:** the playbook render writes its provenance row on every AGENTS.md write, so S3 cannot land without the lock moving; the main loop re-dispatched the unit with the lock in its write set
- **Evidence:** `tools/playbook/instruction_units.py#write_lock_row`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-2
- **Made-by:** lease-dEarlyRed
