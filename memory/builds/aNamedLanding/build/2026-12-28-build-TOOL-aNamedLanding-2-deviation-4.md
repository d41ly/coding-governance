# TOOL-aNamedLanding-2 deviation 4 — the gate's undeclared output keeps its words and moves three line numbers

**Serves:** deviation TOOL-aNamedLanding-2

- **Departs from:** `TOOL-aNamedLanding-2@rev-1` [§6 AC2]
- **Hand-off:** spec-to-code
- **Before:** with no declaration `check-unattended.sh` prints what it prints at the base, times and process ids apart
- **After:** it does, but for the line numbers three of its lines quote from `tools/unattended/unattended.sh`, which are 13 lower
- **Cause:** builder discovery
- **Reason:** the ladder block left that file and the gate prints where in the driver it found each site; the words, the sites, the exit code and the count of `ls-remote` calls are the base's
- **Evidence:** a diff of the two outputs over one scratch clone shows those three lines alone; the preflight and the pass-order leg are byte-identical
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aNamedLanding-2 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-2
- **Made-by:** owner
- **Origin:** written
