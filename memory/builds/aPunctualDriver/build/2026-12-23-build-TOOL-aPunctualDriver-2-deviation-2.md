# TOOL-aPunctualDriver-2 deviation 2 — the new arms stand in a block of their own

**Serves:** deviation TOOL-aPunctualDriver-2

- **Departs from:** TOOL-aPunctualDriver-2@rev-1 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** the arms join tools/unattended/unattended.test.sh, with nothing said of its blocks
- **After:** a region 4 seam closes the block above the arms and opens a second one
- **Cause:** builder discovery
- **Reason:** with the arms added, that block of region 4 ran to 2510 lines (PINNED 2026-12-23), and the suite holds every block to 2500
- **Evidence:** tools/unattended/unattended.test.sh, the arm on in_shard blocks, whose measure reads 2325 with the seam
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aPunctualDriver under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualDriver-2
- **Made-by:** owner
- **Origin:** written
