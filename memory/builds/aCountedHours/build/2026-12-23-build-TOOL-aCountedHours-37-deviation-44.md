# TOOL-aCountedHours-37 deviation 44 — a run whose own copy path is taken by another run's copy stops with exit 2

**Serves:** deviation TOOL-aCountedHours-37

- **Departs from:** TOOL-aCountedHours-37@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** a copy under the run's own process id was a dead run's, removed like the others
- **After:** where that copy has another owner line the run names it, exits 2 before its trap is set, and leaves it
- **Cause:** review finding
- **Reason:** two shell installs can hand out one process id, and the exit trap would otherwise remove the other run's copy
- **Evidence:** tools/run-gates/pass-legs.sh and tools/run-gates/run-gates.test.sh
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-37
- **Made-by:** lease-aCountedHours
- **Origin:** written
