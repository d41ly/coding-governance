# TOOL-dOwnedPocket-2 deviation 2 — two nested helpers the inventory does not list, and the fixture's file writer takes bytes

**Serves:** deviation TOOL-dOwnedPocket-2

- **Departs from:** TOOL-dOwnedPocket-2@rev-1 [4. Design / Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory lists build_git_fault, the changed derive_blob_segments, FIXTURE_BASE_BREAKS, FIXTURE_GIT_FAULTS and the eight plant names
- **After:** also run_faulted, nested in build_git_fault, the stand-in it returns; and test_no_branch_read, nested in run_selftest, the two terms (a count line holding `· 0 another branch's ·`, no line holding ` pocket · branches`) that both the green run's check and the pocket-registered lambda call. build_fixture's nested write_fixture_file now writes bytes as they are, so pocket-base-not-utf8's byte 0xFF reaches the file. lexicon.py --suggest answers OK for run_faulted and test_no_branch_read as py.function
- **Cause:** builder discovery
- **Reason:** a stand-in for subprocess.run that raises cannot be a lambda, and the design gives the same two terms to two checks, so they are one helper rather than a copy (reuse)
- **Evidence:** tools/memory-tree/record_kinds.py#build_git_fault; tools/memory-tree/record_kinds.py#run_selftest; tools/memory-tree/record_kinds.py#build_fixture
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dOwnedPocket under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dOwnedPocket-2
- **Made-by:** lease-dOwnedPocket
- **Origin:** written
