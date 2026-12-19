# TOOL-dEarlyRed-6 deviation 2 — the fifth moved arm reads the render's count, since its gap record prints no clean line

**Serves:** deviation TOOL-dEarlyRed-6

- **Departs from:** `TOOL-dEarlyRed-6@rev-1` [S5]
- **Hand-off:** spec-to-code
- **Before:** S5 has each of the five moved arms assert that the head carries no count and that the clean line carries it
- **After:** four arms read the clean line; the write_without_live arm, whose gap record is a check 30 finding, asserts no count in the head and render_asbuilt_view records equal to 1
- **Cause:** builder discovery
- **Reason:** with a finding standing --check-asbuilt prints its finding count and no clean line, so the count that line would carry is read from render_asbuilt_view, its one source
- **Evidence:** `tools/memory-tree/gen_build_index.py#cmd_check_asbuilt`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-6
- **Made-by:** lease-dEarlyRed
