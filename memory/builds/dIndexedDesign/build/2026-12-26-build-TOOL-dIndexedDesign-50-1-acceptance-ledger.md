# TOOL-dIndexedDesign-50 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-50
**Caused-by:** TOOL-dIndexedDesign-50

The unit had nothing left to build. The main loop observed it on 2026-12-26, node d, at `6f6c72932c`, the records commit that closes unit 44; `13ad8a5c35c36780cc867fca52c2a55fa329303b`, unit 16's pass commit, carries S1.

**Evidences:** TOOL-dIndexedDesign-50
- AC1 — `COVERAGE_KEY` — the `git log --reverse -S` search from the run's base printed unit 16's pass commit alone, and
  that commit adds `COVERAGE_BRIEF` too.
- AC2 — `git diff <p>^ <p>` — over the template and the render at the records commit that closes unit 44: nothing.
- AC3 — `coverage: 'only'` — the stub run over the render at `fd73bee7fc`, the records commit that closes unit 35, with one
  coverage finding: `exit: 'complete'`, one synthesis, its prompt carrying `**Serves:** coverage-lens`.
- AC4 — `grep -n "TOOL-dIndexedDesign-50 S3"` — unit 44's ledger holds the note under AC2. OWED at the close: unit 38's,
  written after that unit's pass.
