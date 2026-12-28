# TOOL-aSkippedRung-2 deviation 2 — the pass commit also holds the deviation records, the symbol index and the index render of the pre-commit hook

**Serves:** deviation TOOL-aSkippedRung-2

- **Departs from:** TOOL-aSkippedRung-2@rev-1 [§4]
- **Hand-off:** spec-to-code
- **Before:** the files touched are the check, its suite, the runtime page, the shell-role ledger and its widen record.
- **After:** the pass commit lists those files, this unit's deviation records, the re-rendered `memory/map/generated/symbols.json`, and what the pre-commit hook renders and stages: `memory/LIVE.md`, the build README and this unit's spec, each moved only by the index generator.
- **Cause:** builder discovery
- **Reason:** build.divergence proceed-recorded puts each deviation record in the pass commit, and the hook renders the build index from the new records. PLAY-aKeenWhetstone-2 met the same. The symbol index is generated from the changed sources, and the hook refuses a commit that leaves it stale.
- **Evidence:** the check 9 block of `.githooks/pre-commit`, which runs the index generator with `--write-staged`, the hook's `STALE symbols.json` line on the first attempt, and the staged paths of the pass commit. (DERIVED from the builder probe, node a, 2026-12-26)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aSkippedRung under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSkippedRung-2
- **Made-by:** owner
- **Origin:** written
