# TOOL-aCountedHours-39 deviation 36 — a third function stands beside the two the inventory names

**Serves:** deviation TOOL-aCountedHours-39

- **Departs from:** TOOL-aCountedHours-39@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the inventory names print_start_line and read_start_writes
- **After:** derive_touched_pairs leaves the index pairs that touch a declared path, and print_start_line hands check_path_held that shorter list
- **Cause:** builder discovery
- **Reason:** with twenty paths a side and this repository's pairs the line cost about 8 s, and with the shorter list under 2 s, for the same answers (PINNED 2026-12-23)
- **Evidence:** tools/unattended/unattended.sh
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-39
- **Made-by:** lease-aCountedHours
- **Origin:** written
