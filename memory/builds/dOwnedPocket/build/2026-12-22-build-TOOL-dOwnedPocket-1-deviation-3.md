# TOOL-dOwnedPocket-1 deviation 3 — two identifiers the inventory does not list: the FIXTURE_POCKETS table and read_branch_pockets's nested derive_blob_segments

**Serves:** deviation TOOL-dOwnedPocket-1

- **Departs from:** TOOL-dOwnedPocket-1@rev-1 [4. Design / Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory lists four new functions, parse_record_kinds, derive_pocket_segments, read_branch_pockets and write_fixture_commit, and the three plant names
- **After:** also the module constant FIXTURE_POCKETS, each pocket plant's common-dir entries, which replaces the two-plant tuple test of build_fixture, and derive_blob_segments, nested in read_branch_pockets, the one parse of a batch's registry blob that both batches call; lexicon.py --suggest derive_blob_segments --as py.function answers OK
- **Cause:** builder discovery
- **Reason:** five plants now make common-dir entries and two blob batches parse registries the same way, so each second instance is one table and one helper rather than a copy (reuse)
- **Evidence:** tools/memory-tree/record_kinds.py#read_branch_pockets; tools/memory-tree/record_kinds.py#FIXTURE_POCKETS
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dOwnedPocket under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dOwnedPocket-1
- **Made-by:** lease-dOwnedPocket
- **Origin:** written
