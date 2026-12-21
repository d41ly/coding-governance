# TOOL-dSettledFork-5 deviation 9 — the manifest reader is read_paid_leg, as read_leg_argv already names another function

**Serves:** deviation TOOL-dSettledFork-5

- **Departs from:** TOOL-dSettledFork-5@rev-1 [4. Design, The verb (S1)]
- **Hand-off:** spec-to-code
- **Before:** step 5 and the Inventory row name a new shell function read_leg_argv that gives the manifest path, the leg's ceiling and its argv
- **After:** the function is read_paid_leg, with that contract and the globals PL_MANIFEST, PL_CEILING, PL_ARGV and PL_WHY; read_leg_argv keeps its own contract
- **Cause:** builder discovery
- **Reason:** unattended.sh already defines read_leg_argv (run dir, R, leg name -> the leg's argv in R's manifest, space-joined) for the inherited-red asks; a second definition would replace it in the one shell and break those callers
- **Evidence:** tools/unattended/unattended.sh#read_leg_argv at blob ab56a9470874, line 14042
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSettledFork under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSettledFork-5
- **Made-by:** lease-dSettledFork
- **Origin:** written
