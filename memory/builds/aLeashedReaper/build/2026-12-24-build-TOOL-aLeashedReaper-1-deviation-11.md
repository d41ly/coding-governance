# TOOL-aLeashedReaper-1 deviation 11 — a runner that has ended gets no signal, and its tree is not walked again

**Serves:** deviation TOOL-aLeashedReaper-1

- **Departs from:** TOOL-aLeashedReaper-1@rev-2 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** part 6 sends TERM to the runner, KILL to its descendants and, after the grace, KILL to a runner that is still there, each by its pid; a trap that enters a second time takes the same steps
- **After:** the runner is signalled only while bash's own job table lists it as running, asked before the tree is built, before the TERM and before the last KILL; where the first answer is no, nothing is sent; the watch asks the same table, and a runner that ends by itself right at the limit keeps its own code
- **Cause:** review finding
- **Reason:** the grace also waits for a descendant, so the runner can end and be reaped meanwhile, and its pid can then name a process of anyone; the descendants' KILL stays, since they were listed from a live runner
- **Evidence:** tools/run-gates/pass-legs.sh
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aLeashedReaper that takes the second review's items, under build.divergence proceed-recorded; the fix brief 2026-12-24-prompt-TOOL-aLeashedReaper-1-fix-brief orders it
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aLeashedReaper-1
- **Made-by:** owner
- **Origin:** written
