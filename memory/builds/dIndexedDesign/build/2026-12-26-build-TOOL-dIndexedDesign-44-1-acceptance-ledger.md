# TOOL-dIndexedDesign-44 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-44
**Caused-by:** TOOL-dIndexedDesign-44

The unit had nothing left to build. The `gov-researcher` of `memory/builds/dIndexedDesign/build/2026-12-26-build-TOOL-dIndexedDesign-35-compare.md` observed it on 2026-12-26, node d, at `13ad8a5c35c36780cc867fca52c2a55fa329303b`, unit 16's pass commit, which carries S1 to S4 and the arm `runCoverageArms`. Each reading was red over a staged copy.

**Evidences:** TOOL-dIndexedDesign-44
- AC1 — `coverage: 'with'` — five lenses returning findings and a dead coverage agent: `exit: 'deferred-platform'`, and
  `pending` held `find:coverage`. With the coverage slot left out of the finder counts the run returned `complete`.
- AC2 — `coverage: 'only'` — the one finding reached the Verify stage tagged lens `coverage`, the run returned
  `exit: 'complete'`, and the synthesis prompt carried `**Serves:** coverage-lens`.
  Note `TOOL-dIndexedDesign-50 S3`: from unit 16's pass tip an `only` run writes its record under a stub; the build's own
  reading runs after the landing, since the spawn guard refuses the edited harness until then.
- AC3 — `coverage: 'only'` — a dead coverage agent returned `deferred-platform`, `pending` was `['find:coverage']` and the
  note read `(1/1 died)`; the copy without the counts read `(0/0 died)`.
- AC4 — `find-coverage.json` — under the run's key no coverage agent ran and the log opened `reused find:coverage from`;
  under a stale key it ran. The copy that ignored the file and the copy without the key test each failed.
