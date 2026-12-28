# PLAY-aKeenWhetstone-3 deviation 8 — the pass commit also holds the deviation records and the index render of the pre-commit hook

**Serves:** deviation PLAY-aKeenWhetstone-3

- **Departs from:** PLAY-aKeenWhetstone-3@rev-1 [§4]
- **Hand-off:** spec-to-code
- **Before:** the files touched are the twelve files of the run, of which this pass writes two.
- **After:** the pass commit lists those two files, this unit's deviation records, and what the pre-commit hook renders and stages: the build README and this unit's spec, each moved only inside its generated regions and the README's generated record count.
- **Cause:** builder discovery
- **Reason:** build.divergence proceed-recorded puts each deviation record in the pass commit, and the hook renders the build index from the new records. Units 1 and 2 met the same. No product path and no raw file is in the commit.
- **Evidence:** the staged paths of the pass commit, and deviation 2 of unit 2. (DERIVED from the builder's probe, node a, 2026-12-26)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aKeenWhetstone under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** PLAY-aKeenWhetstone-3
- **Made-by:** lease-aKeenWhetstone
- **Origin:** written
