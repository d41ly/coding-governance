# TOOL-dLeanLanding-1 deviation 1 — the inherited-red block's stub generator answers the one listing read

**Serves:** deviation TOOL-dLeanLanding-1

- **Departs from:** `TOOL-dLeanLanding-1@rev-1` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** section 7 names the h9b arm as the suite change; the inherited-red block's stub generator `bin/asks.sh` answers `--tsv` with no `--ready` with `examined 0` and no rows
- **After:** that stub also lists every filed id of the fixture's backlogs when no `--ready` is passed, so its reuse arms read the listing the close now reads once
- **Cause:** builder discovery
- **Reason:** the reuse arms of that block (TOOL-dUnstuckLanding-16 AC6 and AC23) reach `write_inherited_asks`, whose lookup now reads `$ASKS_CMD --tsv`; an empty listing would file a second ask where each arm asserts a reuse
- **Evidence:** `tools/unattended/unattended.test.sh#write_ih_asks`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dLeanLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLeanLanding-1
- **Made-by:** lease-dLeanLanding
- **Origin:** written
