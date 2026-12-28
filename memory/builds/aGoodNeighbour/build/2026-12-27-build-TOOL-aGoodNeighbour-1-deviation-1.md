# TOOL-aGoodNeighbour-1 deviation 1 — the pass commit also holds the unit's own records and the index render of the pre-commit hook

**Serves:** deviation TOOL-aGoodNeighbour-1

- **Departs from:** TOOL-aGoodNeighbour-1@rev-1 [§4]
- **Hand-off:** spec-to-code
- **Before:** the files touched are three files of the playbook kit, its README, one help page and the symbol index.
- **After:** the pass commit lists those files, the acceptance ledger, the deviation records, and what the pre-commit hook renders and stages, each moved only by the index generator.
- **Cause:** builder discovery
- **Reason:** the build brief puts the ledger in the pass commit, build.divergence proceed-recorded puts each deviation record there, and the hook renders the build index from the new records.
- **Evidence:** the check 9 block of .githooks/pre-commit, which runs the index generator with --write-staged, and the staged paths of the pass commit.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aGoodNeighbour under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aGoodNeighbour-1
- **Made-by:** lease-aGoodNeighbour
- **Origin:** written
