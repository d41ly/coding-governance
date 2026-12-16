# TOOL-dLinkedLibrary-117 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-117
**Caused-by:** TOOL-dLinkedLibrary-117

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-14 on node a in
the pass tree reset to `10a3f6ce6c886e0a1deb62e576e9a3c99c26da3f`, against the spec at rev-1, each a direct
`--fixture --plant` run of `tools/memory-tree/adopt_program.py` under `python3` 3.15.2, a `python3 -c` call in
process, or a `git` command the criterion spells. The spec's Gates section declares no `New arm:` line, so no
red is owed for one; every leg of that section is OWED to the main loop at the close, the
`adopt program selftest` leg run whole among them.

**Evidences:** TOOL-dLinkedLibrary-117
- AC1 — `adopt: fixture · ci-census · held` — `python3 tools/memory-tree/adopt_program.py --fixture --plant ci-census`
  over the cut exited 0 and its last line was `adopt: fixture · ci-census · held`. A `python3 -c` probe over its
  output found each tree-case label of the case constants printing exactly one `held` line, none missing or
  repeated, 51 labels (DERIVED at observation, as `tools/memory-tree/adopt_program.py#check_ci_census_plant` builds `trees`). The S3 reading's run of the same plant over the first pass commit ended `held` too.
- AC2 — `TOOL-dLinkedLibrary-102 AC3 only` — with that case's one want in `FX_CI_BREAK_TREES` changed in the
  worktree from `U+2028` to `U+2029`, a real case's want and no synthetic value, the AC1 command exited 1. It
  printed that case `MISSED`, with the scan's `{'.gitlab-ci.yml#(file)': 'refused: unreadable line break U+2028'}`,
  and the other 50 tree cases `held` (DERIVED by the same probe over its output). The module was restored from
  its copy before the first pass commit, which carries the `U+2028` want unchanged.
- AC3 — `scratch tree of its own` — `git grep -n "scratch tree of its own" -- tools/memory-tree/adopt_program.py`
  printed nothing, and `git grep -n "NOT CHECKED" -- tools/memory-tree/adopt_program.py` printed one line, the plant
  docstring's. The pass adds no `def` or `class` line (DERIVED, `git diff -U0` over the module), and
  `git diff 10a3f6ce6 -- memory/map/generated/symbols.json` printed nothing at the pass's head.
- AC4 — `adopt program selftest` — the row's note names the nine plants of
  `tools/memory-tree/adopt_program.py#PLANTS` with their seconds, `python3 3.15.2`, node a, 2026-12-14 and the
  base `8c260ec8f`, the first pass commit the plants ran over, each run one at a time and ending `held`. A
  `python3 -c` probe re-summed the plants' seconds to 581.3 (DERIVED, that probe over the row's note) and found the
  budget column equal to `ceil(sum x 1.5)`, 872 (DERIVED, the same probe), at or under the ceiling 1672 (PINNED, `tools/gate-legs.json`), and no text of the TOOL-dLinkedLibrary-47
  reading or the TOOL-dLinkedLibrary-71 and TOOL-dLinkedLibrary-72 proxies left but their ids in the replacing
  sentence. The `every held leg is budgeted, every budget row resolves` leg is OWED to the close.
- AC5 — `tools/gate-legs.json` — `git diff --stat 10a3f6ce6 -- tools/gate-legs.json` printed nothing.
- AC6 — `gotchas.py --check` — `python tools/memory-tree/gotchas.py --check` exited 0 after
  `gotchas.py --write` re-rendered `memory/gotchas/INDEX.md`, whose one moved row is the record's anchor count,
  and `git grep -n "TOOL-dLinkedLibrary-117"` over the record prints the instance and the remedy lines. The
  `gotchas selftest` leg is OWED to the close.
