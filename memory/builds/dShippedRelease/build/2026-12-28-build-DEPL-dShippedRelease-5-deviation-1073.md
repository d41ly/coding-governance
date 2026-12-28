# DEPL-dShippedRelease-5 deviation 1073 — three more files change: the loop kit's descriptor and README, and the release page of the help

**Serves:** deviation DEPL-dShippedRelease-5

- **Departs from:** `DEPL-dShippedRelease-5@rev-6` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists neither tools/loop/kit.toml, tools/loop/README.md nor help/release.md.
- **After:** The descriptor's policies gain the three keys this kit now reads, the README gains the hold's table, and the release page says that a release holds up a close where build.closes asks for it.
- **Cause:** builder discovery
- **Reason:** The release page said that a release holds up no build's close, which this unit makes untrue under one value. The descriptor lists each policy key the kit reads.
- **Evidence:** `help/release.md#Releasing-a-landed-commit`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-5
- **Made-by:** lease-dShippedRelease
- **Origin:** written
