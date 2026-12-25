# TOOL-aCountedHours-38 deviation 27 — the landing is found by following first parents, since the two rev-list flags together find nothing below a merged tip

**Serves:** deviation TOOL-aCountedHours-38

- **Departs from:** TOOL-aCountedHours-38@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** one git rev-list with --first-parent and --ancestry-path together finds the commit on the first-parent line that holds the pass commit
- **After:** one git rev-list with --ancestry-path and --parents, whose rows an awk program follows by first parent to the landing
- **Cause:** builder discovery
- **Reason:** for a pass commit that is not the tip of its merged branch the two flags together print nothing, as probed on a side branch of two commits, so the pass would have been graded as if it had landed by itself
- **Evidence:** tools/unattended/check-unattended.sh#scan_held_writes
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-38
- **Made-by:** lease-aCountedHours
- **Origin:** written
