# TOOL-aPunctualDriver-3 deviation 6 — the pass also writes the list of pending code purposes

**Serves:** deviation TOOL-aPunctualDriver-3

- **Departs from:** TOOL-aPunctualDriver-3@rev-1 [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the list of files names no file for the purposes of new definitions
- **After:** memory/project/code-purpose-pending.txt is rendered again in a records commit after the pass commit, and holds the new definitions of the suite
- **Cause:** builder discovery
- **Reason:** each row of that list names the commit that brought its definition, so it cannot be written before the pass commit
- **Evidence:** tools/playbook/code_enrich.py, its --write verb
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aPunctualDriver under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualDriver-3
- **Made-by:** owner
- **Origin:** written
