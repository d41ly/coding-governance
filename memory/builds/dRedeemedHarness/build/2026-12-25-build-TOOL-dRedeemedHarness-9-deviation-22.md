# TOOL-dRedeemedHarness-9 deviation 22 — the shared fixture's four specs carried a section 8 before this pass

**Serves:** deviation TOOL-dRedeemedHarness-9

- **Departs from:** `TOOL-dRedeemedHarness-9@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** the goal and §4 say `build_specced_tree` prints no section 8, and AC4 counts nine unready bodies at the base
- **After:** its body, section 8 included, moved into `write_ready_spec` unchanged, and the AC4 pattern found eight at this pass base fd261969ba
- **Cause:** builder discovery
- **Reason:** the merge of the default branch at 719f94720d brought the section into that one printf, so S2 is a move there and a repair only at the nine sites of S3
- **Evidence:** tools/unattended/unattended.test.sh#build_specced_tree
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-9
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
