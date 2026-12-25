# TOOL-aCountedHours-38 deviation 40 — --dispatch refuses a path git spells another way

**Serves:** deviation TOOL-aCountedHours-38

- **Departs from:** TOOL-aCountedHours-38@rev-1 [3. Non-goals]
- **Hand-off:** spec-to-code
- **Before:** what --dispatch refuses stays as it is
- **After:** it refuses a --writes path holding a backslash, or matching a tracked file or directory only when letter case is ignored, and names git's spelling. Two pairs of older refusals share one text each, absolute with parent segments and glob with whitespace, and refuse the same paths
- **Cause:** review finding
- **Reason:** closing review H1: a declaration in another spelling reserved nothing. The driver stands at the ceiling of its refusal census, so the two new sites are paid for by the two merged pairs
- **Evidence:** tools/unattended/unattended.sh, scan_path_spelling and verb_dispatch
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-38
- **Made-by:** lease-aCountedHours
- **Origin:** written
