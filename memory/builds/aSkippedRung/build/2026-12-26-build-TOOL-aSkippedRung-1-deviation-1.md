# TOOL-aSkippedRung-1 deviation 1 — the pass commit also holds this record, the symbol index and the index render of the pre-commit hook

**Serves:** deviation TOOL-aSkippedRung-1

- **Departs from:** TOOL-aSkippedRung-1@rev-1 [§4]
- **Hand-off:** spec-to-code
- **Before:** the files touched are three files of the deployer, the runtime descriptor and two help pages.
- **After:** the pass commit lists those files, this record, the re-rendered `memory/map/generated/symbols.json`, and what the pre-commit hook renders and stages: `memory/LIVE.md`, the build README and this unit's spec, each moved only by the index generator.
- **Cause:** builder discovery
- **Reason:** build.divergence proceed-recorded puts each deviation record in the pass commit, and the hook renders the build index from the new records. The symbol index is generated from the changed sources, and the hook refuses a commit that leaves it stale. TOOL-aSkippedRung-2 met the same.
- **Evidence:** the check 9 block of `.githooks/pre-commit`, which runs the index generator with `--write-staged`, and the staged paths of the pass commit. (DERIVED from the builder probe, node a, 2026-12-26)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aSkippedRung under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSkippedRung-1
- **Made-by:** owner
- **Origin:** written
