# TOOL-dSteadyBar-12 deviation 17 — the table cites the copy line above section 13's govkit stub, one line before the stub

**Serves:** deviation TOOL-dSteadyBar-12

- **Departs from:** `TOOL-dSteadyBar-12@rev-1` [4. Design, what the code does today]
- **Hand-off:** spec-to-code
- **Before:** the stub that imports no sibling and starts no program is at line 5006 of the canary
- **After:** the stub starts at line 5007, and the sibling import and kid.py went into it there
- **Cause:** builder discovery
- **Reason:** line 5006 copies the runner into the fixture and the printf that writes govkit.py is the next one; the claim about the stub itself is true
- **Evidence:** `tools/run-gates/run-gates.test.sh@f1821e14ff:5007`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-12
- **Made-by:** lease-dSteadyBar
- **Origin:** written
