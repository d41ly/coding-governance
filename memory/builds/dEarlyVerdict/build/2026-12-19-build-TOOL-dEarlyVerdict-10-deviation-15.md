# TOOL-dEarlyVerdict-10 deviation 15 — the Red-fix verb's AC8 median is over the bound, by the slug-grammar read it already paid

**Serves:** deviation TOOL-dEarlyVerdict-10

- **Departs from:** `TOOL-dEarlyVerdict-10@rev-1` [§6 AC8]
- **Hand-off:** spec-to-code
- **Before:** AC8 holds the Red-fix verb's median over five runs in AC5's routed state under 1000 ms
- **After:** the verb read 2193 2788 1435 1638 1524 ms with MT the worktree's kit, median 1638; read_head_change adds 34 to 51 ms of it, and with the kit copied into the clone it read 965 970 943 927 973 ms against the base verb's 910 904 882 926 919
- **Cause:** builder discovery
- **Reason:** a profile of the routed run put 1285 of 1519 ms in build_id_re, whose read_slug_class runs three policy.py get processes against the repository the kit lives in; that read precedes the routed test since TOOL-dEarlyVerdict-1 and this unit does not touch it, so no build of this unit's scope brings the routed median under the bound
- **Evidence:** `tools/memory-tree/routed_commits.py#build_id_re`, `tools/memory-tree/tree_lib.py#read_policy_value`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-10
- **Made-by:** owner
