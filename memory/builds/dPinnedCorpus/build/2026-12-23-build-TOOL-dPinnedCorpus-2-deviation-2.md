# TOOL-dPinnedCorpus-2 deviation 2 — AC4's path listing names the pass's deviation records beside test_recall_floor.py, since a recorded mismatch rides in the pass commit

**Serves:** deviation TOOL-dPinnedCorpus-2

- **Departs from:** TOOL-dPinnedCorpus-2@rev-1 [AC4]
- **Hand-off:** spec-to-code
- **Before:** AC4's second probe, git show --name-only --format= <unit commit>, prints tools/memory-recall/test_recall_floor.py and no other path.
- **After:** at efaddee754 it prints tools/memory-recall/test_recall_floor.py, this build's two deviation records of TOOL-dPinnedCorpus-2 (memory/builds/dPinnedCorpus/build/2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-1.md and -deviation-2.md), and the build-index render that the pre-commit hook requires once those records are added: memory/LIVE.md, memory/builds/dPinnedCorpus/README.md, and the gen:spec-records block of memory/builds/dPinnedCorpus/spec/2026-12-23-spec-TOOL-dPinnedCorpus-2.md. tools/memory-recall/test_recall_floor.py is the only product path that moves. check-recall.py, recall-fixture.json, .memory-tree.conf and tools/gate-legs.json are absent from the listing.
- **Cause:** builder discovery
- **Reason:** proceed-recorded puts each mismatch's deviation record in the pass commit, and deviation 1 is one. An added record changes the record set, and check 9 of `doc.hygiene#the-check-catalog-all-in-tools-memory-tree-check-memory-hygiene-sh-this-file-is-the-prose-home` refuses the commit until the build index is re-rendered, so the commit cannot list one path alone. AC4's red-when names only a literal, the SINGLE pin, check-recall.py, recall-fixture.json or .memory-tree.conf moving, and none of them does.
- **Evidence:** Builder pass on node d, 2026-12-23: the first commit attempt, holding the product file and the two records, was refused by pre-commit with the hygiene gate's check-9 failure and `build-index DRIFT`; `gen_build_index.py --write` then wrote LIVE.md, the build README and the spec's records block. `git show --name-only --format= efaddee754` lists those six paths. (DERIVED from the builder's probe)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dPinnedCorpus under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dPinnedCorpus-2
- **Made-by:** lease-dPinnedCorpus
- **Origin:** written
