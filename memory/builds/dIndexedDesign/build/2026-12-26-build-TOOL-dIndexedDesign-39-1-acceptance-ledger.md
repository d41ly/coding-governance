# TOOL-dIndexedDesign-39 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-39
**Caused-by:** TOOL-dIndexedDesign-39

The unit had nothing left to build. The main loop observed AC1 and AC2, and the `gov-researcher` of `memory/builds/dIndexedDesign/build/2026-12-26-build-TOOL-dIndexedDesign-35-compare.md` observed AC3, on 2026-12-26, node d. Unit 16's pass commit, `13ad8a5c35c36780cc867fca52c2a55fa329303b`, carries S1.

**Evidences:** TOOL-dIndexedDesign-39
- AC1 — `bash tools/workflows/check-verifier-fanout.sh <file>` — over the render at each of the two commits
  `git log --format=%H` lists from the run's base, `aed521bae6` and `13ad8a5c35`, unit 16's the second: exit 0 each time.
  Note, TOOL-dIndexedDesign-53 S12: the list is read again at the last pass and `check-verifier-fanout.sh` exits 0 over each blob:
  `aed521bae6`, `13ad8a5c35`, `fdeaf90599`, `a24caeb505` and the working render.
- AC2 — `check-verifier-fanout.sh` — over a scratch copy with a sixth `SPEC_LENSES` entry: exit 1, naming `SPEC_LENSES` as
  not one of the bounded forms, and a `SLOTS` line naming the literal `unit-spec`.
- AC3 — `COVERAGE_BRIEF` — `git show` of unit 16's pass commit adds it and `phase('Coverage')`; neither `git log -S` search
  for a coverage lens entry printed a commit, where the same searches for `grounding` over all history did.
- AC4 — `grep -n "TOOL-dIndexedDesign-39 S3"` — over unit 35's ledger it printed the note under AC1, naming
  `check-verifier-fanout.sh`.
