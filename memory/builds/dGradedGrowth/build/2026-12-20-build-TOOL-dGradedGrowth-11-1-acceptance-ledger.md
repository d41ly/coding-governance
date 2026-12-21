# TOOL-dGradedGrowth-11 — acceptance ledger

**Serves:** log TOOL-dGradedGrowth-11
**Made-by:** lease-dGradedGrowth
**Caused-by:** TOOL-dGradedGrowth-11

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon, which was green. Every
observation below is the builder's probe of 2026-12-20 from base `3d4fc859ea`, over a scratch fixture built as arm 55 builds its own. AC1 to AC3 ran the
checker as the criteria spell it. The Python program of arm 55 then ran whole, taken out of the suite, over the
unit's checker, the base's, and five copies of the unit's with one thing changed. Every case was green on the
unit's checker. Red on the base's checker: `owned`, `unattributed` and `git-dir`; `pinned` was green on it, as the
spec says. Each changed copy turned one case red and no other: the role test cut, `owned`; the evidence test cut,
`unattributed`; a `gov_oid` against `oid` test added, `pinned`; either half of the base read left inheriting,
`git-dir`. Owed at the close: the arm inside its own suite, with the RED-first observation of each `New arm:` line
of the spec's section 6, and `check_roles.py` over this tree, the `roles catalogue` leg.

**Evidences:** TOOL-dGradedGrowth-11
- AC1 — `grew from` — with the `adopter-owned` row and with the `unattributed` one the checker exited 1 with one R5 defect, `grew from 4612 to 9012`, and no `BUDGET WARN` line for the role; on the base's checker both exited 0 with `kit-owned source` (DERIVED: the two runs).
- AC2 — `growth not graded: kit-owned source` — the `pinned` row, its `gov_oid` and `oid` apart, exited 0 with it; with a test on that difference added the same row exited 1 with `grew from`.
- AC3 — `grew from` — with `GIT_DIR` naming an empty repository the R5 line was the one printed without it, sizes and base sha the same; the base's checker said `no remote to compare against`, and with only `read_base_source` inheriting the warn line said `git ls-tree failed at the base`.
- AC4 — `unattributed` — `git grep` found it beside `adopter-owned` in `tools/roles/check_roles.py`, `tools/roles/README.md` and `help/size-caps.md`, and found `--pin` beside the merged update in each.
- AC5 — `tools/roles/adopt-roles.test.sh` — `sh_hygiene.py --shell-role --measure` printed 2751 for it, the count its row in `memory/project/shell-role.txt` holds, and the row names `2026-12-20-build-TOOL-dGradedGrowth-11-widen-3` (DERIVED: the measure run).
