# TOOL-dWellOiledMachine-97 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-97
**Caused-by:** TOOL-dWellOiledMachine-97

This pass ran no merge bar and no self-test suite; the one gate it ran is the naming lexicon, which exited 0. The
pass started from base `731fc6b1a`. It writes S15's code: the checker's `arm_walk` block is deleted, `extract_gates`
is bound from the memory-tree kit beside `NOT_A_TOKEN`, the `arm_walk` parity row and both copies' marker lines
name `design_lib.py` as the canonical, and the checker's two comments naming the old pattern are reworded. Spec 94
already carries S24's rev bump (CLOSED at rev-6), so the pass writes no spec-94 text. `<spec N>` is as the spec's
§6 defines it. Every command below ran from the repository root unless it names another directory.

**Evidences:** TOOL-dWellOiledMachine-97
- AC1 — `git ls-files --error-unmatch` over the quoted pair exited `0`; S1's walk over the same pair printed only
  `subprocess calls 36`; the glob count over 94's S14 and AC8 bullets printed `0`; the flattened S14 slice of
  `<spec 94>` counted `1`, `1` and `1` for the two paths and `TOOL-dWellOiledMachine-97 S1` (PINNED 2026-12-18).
- AC2 — `node -e` in `tools/runtime/` printed `2026-09-10T00:26:40Z` for session
  `00000000-0000-0000-0000-000000000081`, the fixture's last line's `sessionId`, and `none` for
  `fixture-session`, both at `2026-09-10T00:25:20Z`; `grep -c 'build_limit_payload "$LIMIT_SID"'` over
  `tools/runtime/stall-recorder.test.sh` printed `4` (PINNED 2026-12-18).
- AC3 — `python supervise.py --fixture --plant limit` from `tools/runtime/` printed `supervise: PASS — 0 failed`,
  its limit plant asserting the journaled stall's `limit_record` is `last` and journaling a limit hold an hour
  ahead; the `sessionId` grep over `<spec 94>` printed `2` and over 97's S9 printed `1` (PINNED 2026-12-18).
- AC4 — amended rev-5 — withdrawn with S11 and S12 (94 §8 F4): nothing to observe.
- AC5 — 94's AC15 command over its S21 printed `0`; `grep -c "VERBS.template.md runtime.md"` over `<spec 90>`
  printed `1` (PINNED 2026-12-18).
- AC6 — amended rev-4 — withdrawn with S14: unit 92 is WONTDO.
- AC7 — `GATES_HEAD` and `def extract_gates` over the checker each counted `0`; `def extract_gates` over
  `design_lib.py` counted `1`; the parity-row `grep -cF` printed `1` (PINNED 2026-12-18). The checker loaded
  as a module binds `extract_gates` to the kit's own function object, slices spec 97's Gates and returns `None`
  for a text with no Gates heading. The parity row's `blk` extractor over `design_lib.py` and `seen_red.py` read
  the two blocks equal, and read them unequal over a scratch copy of `seen_red.py` with its heading pattern
  changed. `gen_map.py --check` reads green in the commit hook's `codebase-map coverage + freshness` leg after
  `gen_map.py --write`. `check-spec-tokens.py --spec <spec 97>` is a gate leg and is owed to the close.
- AC8 — each of the seven leg names counted `1` over `<spec 94>` (PINNED 2026-12-18).
- AC9 — 97's S17 slice counted `2` for `staged break` and `0` for `before and after this` (PINNED 2026-12-18).
- AC10 — 94's S3 slice counted `3` for `fixture-store`, its S24 slice `1` for `read as deleted`, and its AC2 and
  AC17 bullets `0` for units 33 and 72 (PINNED 2026-12-18).
- AC11 — 94's S26 slice counted `1` for `TOOL-dWellOiledMachine-93`, `1` for `tree-wide re-render` and `0` for
  `read_spec_writes` (PINNED 2026-12-18).
- AC12 — amended rev-4 — withdrawn with S20: unit 92 is WONTDO.
- AC13 — amended rev-4 — withdrawn with S21 and S22.
- AC14 — amended rev-4 — withdrawn with S23: unit 92 is WONTDO.
- AC15 — the loop over unit 94, with `check_amended_before_built` loaded from `<spec 98>` and `LIB` set, printed
  nothing (PINNED 2026-12-18).
- AC16 — §4's fixture script printed `ordered []`, `late [94]`, `unamended [94]` and last the subject naming
  `TOOL-dWellOiledMachine-91` (PINNED 2026-12-18).

Found while building, folded by M3 with no criterion moved: `seen_red.py`'s module docstring named the checker's
walk as the one it carries; it now names `design_lib.py`'s.

Owed to the main loop at the close: no arm is added or moved (spec §7). The `arm_walk` parity row's new canonical is
read by the `python resolver (behaviour + inline parity + idiom ban)` leg, and `spec tokens` runs AC7's checker
call, both at the bar.
