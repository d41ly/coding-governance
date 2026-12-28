# PLAY-aKeenWhetstone-2 deviation 2 — the pass commit also holds the deviation records and the index render of the pre-commit hook

**Serves:** deviation PLAY-aKeenWhetstone-2

- **Departs from:** PLAY-aKeenWhetstone-2@rev-1 [AC10]
- **Hand-off:** spec-to-code
- **Before:** the unit's pass commit lists the four files of section 4 and no other path.
- **After:** the pass commit lists those four files, this unit's deviation records, and two files the pre-commit hook renders and stages: the build README and this unit's spec, each moved only inside its generated regions and the README's generated record count.
- **Cause:** builder discovery
- **Reason:** build.divergence proceed-recorded puts each deviation record in the pass commit, and the hook renders the build index from the new records. Unit 1 met the same and recorded it as deviation 1. No result, pick or product code is in the commit.
- **Evidence:** the staged paths of the pass commit, and the record of unit 1's deviation 1. (DERIVED from the builder's probe, node a, 2026-12-26)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aKeenWhetstone under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** PLAY-aKeenWhetstone-2
- **Made-by:** lease-aKeenWhetstone
- **Origin:** written
