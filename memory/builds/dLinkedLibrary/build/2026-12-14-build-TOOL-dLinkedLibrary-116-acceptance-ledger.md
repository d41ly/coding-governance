# TOOL-dLinkedLibrary-116 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-116
**Caused-by:** TOOL-dLinkedLibrary-116

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-14 on node a in
the pass tree cut from `e6534da853144d4aefe26c6b361dd4237fcf9cdb`, against the spec at rev-4, each a fixture
plant of the unit's own CLI, a `python -c` style call in process, or a `grep` the criterion spells. The pass
started from the fifth pass's patch, applied with `git apply --3way` at that base, its generated renders
re-rendered by their generators there. Every `New arm:` line of the spec's Gates section is OWED to the main
loop at the close, red on its staged break and then green, and so is every leg of that section;
`tools/unattended/unattended.test.sh` is a slow suite, run only on the owner's opt-in.

**Evidences:** TOOL-dLinkedLibrary-116
- AC1 — `--graded-scouts tFix` — `python tools/codebase-map/house_index.py --fixture --plant slot` exited 0
  and printed `house-index fixture slot: passed`; its `--graded-scouts` arm printed one four-field row per
  record, records 1, 2 and 5 `matched`, `searched` and `matched`, record 4 `stale`, and records 3, 6 and 7
  `not-searched` with the reasons `the record has no Matches section`, `the record carries no **Index:** line`
  and `the index was rendered at 0badc0de, which names no commit here` (PINNED, the plant's `grades` table in
  `tools/codebase-map/house_index.py#check_slot`). The first `New arm:` line's red is OWED to the close.
- AC2 — `not searched — the index was rendered at` — the same run printed an `ok` line for every row of the
  plant's want table, record 4 among them, and records 6 and 7 printed `not searched — ` with their reasons.
- AC3 — `2 reuse scout record(s) name 1 of 2 unit(s)` — the item's awk program, cut from
  `tools/unattended/unattended.sh` as staged and run over the stub's three rows, printed `2 1 1`, and over the
  `not-searched` row alone `0 0 1` (PINNED, the stub's rows in the `reuse-probed` block of
  `tools/unattended/unattended.test.sh`), the counts the MET and UNMET lines print; `bash -n` parsed both files.
  The criterion's close run is OWED: only that block observes it, a slow suite's arm, with the fourth
  `New arm:` line's red on the base's awk counting every row.
- AC4 — `--graded-scouts` — `grep -c` printed `1` for each of the four files, and the `reuse-probed` row
  pipeline printed `1`.
- AC5 — `writer-gone` — `python tools/memory-tree/record_kinds.py --fixture --plant writer-gone` exited 1 with
  one red, `row research: its writer program gone_writer.py is the basename of no tracked file`, and the
  baseline `--fixture` run exited 0 printing `record-kinds: green` and no writer red.
  `git grep -c "reuse-lookups" -- tools/memory-tree memory/HYGIENE.md` printed nothing. The `--check` half is
  the `record-kinds` gate leg, which the role hook refused in this pass: OWED to the close, with the third
  `New arm:` line's red.
- AC6 — `row reuse-lookups` — `tools/memory-tree/record_kinds.py#check_writer_programs` called in process over
  the base's `record-kinds.toml` rows (68 rows, 10 of them `hand`, DERIVED by that call) returned one red,
  `row reuse-lookups: its writer program reuse_lookup.py is the basename of no tracked file`, and over the
  pass's 67 rows (DERIVED by the same call) none.
- AC7 — `adopt program selftest` — `git diff --stat` from the pass's base over
  `tools/run-gates/selftest-budgets.txt`, `tools/memory-tree/adopt_program.py` and `tools/gate-legs.json`
  printed nothing before the commit, and none of the three is staged; the pass ran no plant of
  `tools/memory-tree/adopt_program.py#PLANTS`. The same command over the pass's commit is the main loop's to
  re-read at the merge.
- AC8 — `check_inside` — `python tools/codebase-map/house_index.py --fixture --plant bench` exited 0 and
  printed `house-index fixture bench: passed`; each traversal case, `slug` `../../x`, `short` `../h` and
  `repo` `..`, exited 2 naming its case id and its field, left no `<top>/out` and left the sentinel
  `<top>/x/kept` standing. The in-process call refused `<top>/memory/builds/../../x` and the builds folder
  itself, and admitted `<top>/memory/builds/a`. The second `New arm:` line's red is OWED to the close.
- AC9 — `tree-removal-path-from-an-unvalidated-input` — `python tools/memory-tree/gotchas.py --for-paths tools/codebase-map/house_index.py`
  listed the class in its checklist, `python tools/memory-tree/gotchas.py --check` exited 0, and
  `python tools/memory-tree/gotchas.py --write` left `memory/gotchas/INDEX.md` as the pass stages it.
- AC10 — `exits 2` — `grep -n "exits 2" help/reuse.md` printed the bench paragraph's line naming the refusal
  of a case field that is no plain path segment.
- AC11 — `pocket codebase-map` — the pass half: `ls "$(git rev-parse --git-common-dir)"` lists `codebase-map`
  on node a, so the leg's one pocket red is expected there; the `record_kinds.py --check` that reads it is the
  `record-kinds` gate leg, which the role hook refused in this pass, so that reading is OWED to the main loop.
  The pass moved and deleted nothing outside the tree. The `grep -nE` over
  `memory/project/dead-path-waivers.txt` printed nothing. The close half is OWED to the main loop on node a,
  after the owner-write ask is answered and before the close's bar.
