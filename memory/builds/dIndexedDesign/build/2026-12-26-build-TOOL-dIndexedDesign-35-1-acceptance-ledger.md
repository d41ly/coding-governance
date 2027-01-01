# TOOL-dIndexedDesign-35 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-35
**Caused-by:** TOOL-dIndexedDesign-35

The unit had nothing left to build. The `gov-researcher` of `memory/builds/dIndexedDesign/build/2026-12-26-build-TOOL-dIndexedDesign-35-compare.md` and the main loop observed it on 2026-12-26, node d, at `13ad8a5c35c36780cc867fca52c2a55fa329303b`, unit 16's pass commit, which carries S1 to S4. S5 is landed code.

**Evidences:** TOOL-dIndexedDesign-35
- AC1 — `node tools/workflows/check-verifier-fanout.js --slots` — over the landed render it printed `each holding 5` and
  exited 0; over a scratch copy with a sixth `SPEC_LENSES` entry it printed `SLOTS` and `literal unit-spec` and exited 1.
  Note `TOOL-dIndexedDesign-39 S3`: from unit 16's pass tip `check-verifier-fanout.sh` admits the rendered harness, so the
  window is only the lack of a `coverage-lens` reading.
- AC2 — `coverage: 'with'` — a stub run spawned the five spec lenses and then the coverage agent, whose finding reached the
  Verify stage tagged lens `coverage`; `grep -c 'key = "coverage"'` over `tools/workflows/lenses.toml` printed 0.
  Note, TOOL-dIndexedDesign-46 S26: the render step is `check-protocol-parity.test.sh --render`, which writes `tier2-review.js`.
- AC3 — `coverage: 'only'` — the coverage agent alone ran, no spec lens, its record carrying `**Serves:** coverage-lens`;
  under `coverage: 'skip'` no coverage agent ran. Staged copies without each skip failed.
- AC4 — `coverage: 'with'` — no share line named `coverage` under it or `'skip'`, and none printed under `'only'`; the
  six-entry copy printed one for `coverage`.
