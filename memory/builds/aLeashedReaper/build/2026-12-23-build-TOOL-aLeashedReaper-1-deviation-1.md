# TOOL-aLeashedReaper-1 deviation 1 — the verb starts a few shells and git once, not one shell

**Serves:** deviation TOOL-aLeashedReaper-1

- **Departs from:** TOOL-aLeashedReaper-1@rev-1 [5. Production-readiness checklist]
- **Hand-off:** spec-to-code
- **Before:** a bar pays one python start and one shell start for the residue verb
- **After:** it also pays what owner.resolve_shell starts to find Git Bash: one probe of each bash on the path and one git --exec-path; the whole verb took 1.3 s with one candidate, inside its 30 s bound (PINNED 2026-12-23, node a)
- **Cause:** builder discovery
- **Reason:** owner.run_shell needs a resolved bash, and resolve_shell finds one by running each candidate
- **Evidence:** tools/process-monitor/owner.py
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aLeashedReaper under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLeashedReaper-1
- **Made-by:** owner
- **Origin:** written
