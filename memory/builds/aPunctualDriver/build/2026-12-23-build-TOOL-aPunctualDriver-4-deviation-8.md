# TOOL-aPunctualDriver-4 deviation 8 — the cost row and the fast-leg field are left to the main session

**Serves:** deviation TOOL-aPunctualDriver-4

- **Departs from:** TOOL-aPunctualDriver-4@rev-1 [4. Design, The fast leg]
- **Hand-off:** spec-to-code
- **Before:** the builder times the command of `policy check` alone, records the reading and applies the field in its pass
- **After:** the pass commit holds neither the row nor the field; the main session times the leg over that commit, records the row, applies the field and stamps the kickoff manifest again
- **Cause:** builder discovery
- **Reason:** the scratch guard refuses that command to a builder, whose one admitted gate is the naming lexicon, and a reading taken by another route would be the same gate run past the refusal
- **Evidence:** the refusal `scratch-guard · rule role-gate` on `python tools/policy/check_policy.py`; `.claude/roles.json`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aPunctualDriver under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualDriver-4
- **Made-by:** owner
- **Origin:** written
