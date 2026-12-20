# TOOL-dWellOiledMachine-1015 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1015

The builder made S1 and stopped at S2, which the write guard refused it; a spec writer made S2. Each criterion was
observed on 2026-12-20 on node a, first at the base and then with the change applied. No suite ran in either pass.

**Evidences:** TOOL-dWellOiledMachine-1015
**Caused-by:** TOOL-dWellOiledMachine-1015
- AC1 — over `tools/settings-merge.py` the two `grep -cF` commands printed 1 and 0 (PINNED 2026-12-20). At the base they
  printed 0 and 1 (PINNED 2026-12-20).
- AC2 — `anchor_at` returned no id of another build over spec 997. At the base it returned 13 (PINNED 2026-12-20).
- AC3 — against the text at `e93009b37`, 14 lines differ (PINNED 2026-12-20), each with its first two cells swapped, and
  the line count is unchanged.

Owed to the main loop: every leg of the spec's section 7.
