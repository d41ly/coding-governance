# PLAY-aKeenWhetstone-1 deviation 1 — AC6's two-file commit also holds the index render of the pre-commit hook and this record

**Serves:** deviation PLAY-aKeenWhetstone-1

- **Departs from:** PLAY-aKeenWhetstone-1@rev-1 [AC6]
- **Hand-off:** spec-to-code
- **Before:** the unit's pass commit lists the two files of the spec's Files touched and no other path.
- **After:** the pass commit lists those two files, this record, and two files the pre-commit hook renders and stages: the build README and the spec, each moved only inside its generated regions and the README's generated record count. The unit authors no other path.
- **Cause:** builder discovery
- **Reason:** the build-index check of the memory hygiene leg compares the generated build index with a fresh render, and a new record under build/ that serves the unit moves the README's record table and the spec's record table, so a commit of the two files alone is refused or completed by the hook; and build.divergence proceed-recorded puts the deviation record in the pass commit.
- **Evidence:** the first commit attempt with the two files staged printed that the generated build index differs from a fresh render, and then 'build-index: staged' for memory/builds/aKeenWhetstone/README.md and memory/builds/aKeenWhetstone/spec/2026-12-26-spec-PLAY-aKeenWhetstone-1.md; the staged diff of both holds only generated lines. (DERIVED from the builder's probe, node a, 2026-12-26)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aKeenWhetstone under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** PLAY-aKeenWhetstone-1
- **Made-by:** lease-aKeenWhetstone
- **Origin:** written
