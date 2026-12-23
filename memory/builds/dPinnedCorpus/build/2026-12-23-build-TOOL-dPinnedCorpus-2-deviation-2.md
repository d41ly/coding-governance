# TOOL-dPinnedCorpus-2 deviation 2 — AC4's path listing names the pass's deviation records beside test_recall_floor.py, since a recorded mismatch rides in the pass commit

**Serves:** deviation TOOL-dPinnedCorpus-2

- **Departs from:** TOOL-dPinnedCorpus-2@rev-1 [AC4]
- **Hand-off:** spec-to-code
- **Before:** AC4's second probe, git show --name-only --format= <unit commit>, prints tools/memory-recall/test_recall_floor.py and no other path.
- **After:** it prints tools/memory-recall/test_recall_floor.py and this build's two deviation records of TOOL-dPinnedCorpus-2, memory/builds/dPinnedCorpus/build/2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-1.md and -deviation-2.md. No product path beyond the one file moves: check-recall.py, recall-fixture.json, .memory-tree.conf and tools/gate-legs.json are absent from the listing.
- **Cause:** builder discovery
- **Reason:** proceed-recorded puts each mismatch's deviation record in the pass commit, and deviation 1 is one, so the commit cannot list one path alone. AC4's red-when names only a literal, the SINGLE pin, check-recall.py, recall-fixture.json or .memory-tree.conf moving, and none does.
- **Evidence:** Builder pass on node d, 2026-12-23: the staged set for the pass commit is test_recall_floor.py plus the two records gov_record.py new deviation wrote and staged; the three spec status edits in the working copy stay unstaged. (DERIVED from git diff --cached --name-only at the pass)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dPinnedCorpus under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dPinnedCorpus-2
- **Made-by:** lease-dPinnedCorpus
- **Origin:** written
