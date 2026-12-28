# PLAY-aKeenWhetstone-1 — acceptance ledger

**Serves:** log PLAY-aKeenWhetstone-1
**Caused-by:** PLAY-aKeenWhetstone-1

One builder pass, commit `315b387308`, on 2026-12-26, node a. `CHECK` is the checker the spec's section 6 names.

**Evidences:** PLAY-aKeenWhetstone-1
- AC1 — `CHECK` — exit 0: no finding, ten sections, eleven rules, seven classes, 16774 bytes (DERIVED).
- AC2 — `CHECK --self-test` — exit 0: 23 plants (DERIVED) over the eight kinds, each caught by its own kind.
- AC3 — `CHECK` over a scratch copy with one summary mark deleted — exit 1 and a `mark` line.
- AC4 — `CHECK` over a scratch copy with an emptied research record — exit 2 and `REFUSING`.
- AC5 — `grep -niE` over the record printed nothing, and "left to the plans" stands inside section 3.
- AC6 — `git show --stat` listed five paths and not two: the hook adds the index render of the build README and the
  spec, and the pass adds its deviation record, `2026-12-26-build-PLAY-aKeenWhetstone-1-deviation-1.md`.
