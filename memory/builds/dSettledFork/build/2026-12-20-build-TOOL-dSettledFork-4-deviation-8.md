# TOOL-dSettledFork-4 deviation 8 — the probe's repository also carries a .unattended.conf

**Serves:** deviation TOOL-dSettledFork-4

- **Departs from:** `TOOL-dSettledFork-4@rev-2` [4. Design, The probe]
- **Hand-off:** spec-to-code
- **Before:** the probe makes a repository whose .memory-tree.conf sets MEMORY_ROOT, FAMILIES and LEG_MANIFEST, then sources the driver and calls load_driver_conf there
- **After:** the probe and the suite arms also write a .unattended.conf reading RUN_CLAIMS="off" at the fixture root before the base commit
- **Cause:** builder discovery
- **Reason:** load_driver_conf exits naming no .unattended.conf at the repo root when that file is absent, so the probe as written could not reach check_red_fixes_seen
- **Evidence:** tools/unattended/unattended.sh#load_driver_conf
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSettledFork under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSettledFork-4
- **Made-by:** lease-dSettledFork
- **Origin:** written
