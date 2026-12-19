# TOOL-dWellOiledMachine-96 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-96
**Caused-by:** TOOL-dWellOiledMachine-96

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py`, `lexicon OK`). The criteria were observed on 2026-12-18 at base
`29e21c98c` with this pass's change applied.

Folded by M3, no design change:
- S3's selftest case spells its two paths from the modules' own locations, the last three segments of
  `design_lib.__file__` and of `gen_build_index.py`'s own file, which read the spec's two paths in this tree: a
  literal kit path in a fixture is what the install-prefix leg bans.
- The spec's citations of `design_lib.py:565-585` and `check-spec-tokens.py:1355` hold other code at HEAD; the
  pass edited `check_dir_shaped`'s caller and `read_arm_lines` by name.

**Evidences:** TOOL-dWellOiledMachine-96
- AC1 — `python -c` from `tools/memory-tree/` over the eight lines printed `tools/memory-tree/design_lib.py` three
  times, `tools/lib/resolve-python.sh`, `tools/memory-tree/gen_build_index.py`, then `None` three times
  (PINNED 2026-12-18).
- AC2 — two `parse_spec_text` entries at `order 1`, the annotated arm's unit listing `gen_build_index.py` and the
  other `design_lib.py`, gave the first the writes `gen_build_index.py` and `design_lib.py`, and
  `derive_parallel_step` printed `no` (PINNED 2026-12-18).
- AC3 — `derive_arm_suite_path` over every line `git grep -h "^New arm:" -- 'memory/builds/*/spec/*.md'` printed
  gave 0 paths carrying a space, a backtick, a parenthesis or a trailing comma, `tools/govkit/govkit.py` among the
  paths, and 0 `None` lines opening with an interpreter word then a token of two or more segments; the line and
  path counts are DERIVED.
- AC4 — the S3 awk over spec 96 printed 4, the `New arm:` grep printed 1, and the `derive_arm_suite_path` grep of
  `unattended-unit.js` and the `joins the build-order write set` grep of the memory-tree README each printed 1
  (PINNED 2026-12-18).
- AC5 — `grep -cF 'arm.split(" · ")[0]'` over `design_lib.py` printed 0 and `grep -c "derive_arm_suite_path(arm)"`
  printed 1 (PINNED 2026-12-18).
- AC6 — `grep -c 'split(" · ")'` over `check-spec-tokens.py` printed 0 and `grep -c read_arm_fields` printed 2;
  its `read_arm_lines` over spec 96 printed `[('tools/memory-tree/gen_build_index.py', [['AC2']])]`
  (PINNED 2026-12-18).
- AC7 — `python tools/codebase-map/gen_map.py --check` exited 0 after `--write`, and
  `python tools/memory-tree/gen_build_index.py --write` re-rendered only this build's README row and the TOOL
  backlog view, the moves this pass's close makes; the parse moved no other build's order.
- AC8 — §4's fixture script, run from the repository root against spec 98's `check_amended_before_built`, printed
  `pass-only 1`, `prefix 1`, `before 0` and `after 1` (PINNED 2026-12-18).

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: the build-index selftest's annotated-arm step case staged against a
  suite path read verbatim up to the first field separator, where it renders `yes`.
- the legs §7 names run at the bar, `build-index selftest`, `spec-tokens self-test` and
  `codebase-map coverage + freshness` among them; the unattended kit's self-test suites are waived for this landing.
