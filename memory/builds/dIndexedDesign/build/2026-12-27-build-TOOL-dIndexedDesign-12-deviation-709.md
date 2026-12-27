# TOOL-dIndexedDesign-12 deviation 709 — TOOL-dIndexedDesign-12's spec revised past the revision its spec audit read

**Serves:** deviation TOOL-dIndexedDesign-12

- **Departs from:** `TOOL-dIndexedDesign-12@rev-1`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dIndexedDesign-12`'s spec as its audited revision rev-1 reads it, at bd390c1a8
- **After:** the spec as the commits under Evidence left it
- **Cause:** builder discovery
- **Reason:** the spec was re-grounded on a main that had moved, took the chain's shared fixes, and was folded level with its own pass after it was built; the departures each fold took in hold records of their own
- **Evidence:** 6e0f4aadb, spec(dOrderedCharter): PLAY-dOrderedCharter-63 rev-1 and TOOL-dIndexedDesign-12 rev-3 — the spec-token checker reads liveness from the header, and the foreign spec it misread names its leg · f4c945f01, records(dClosedLoop): spec re-ground of the 11 unbuilt chain builds against 7c685cecc · 146e0747d, records(dClosedLoop): the chain's ask fold — 11 builds' specs build their own asks · 110667046, records(dClosedLoop): dIndexedDesign and dShippedRelease re-grounded on main at 04fefcde5c, all 166 specs revised · 9172f8981, records(TOOL-dIndexedDesign-1): dispatched; units 9, 12 and 16 folded, and the owed coverage reading filed
- **Risk:** editorial
- **Approver:** author, the unattended run of dIndexedDesign, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-12
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
