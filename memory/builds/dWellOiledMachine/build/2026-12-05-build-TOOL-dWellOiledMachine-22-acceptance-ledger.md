# TOOL-dWellOiledMachine-22 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-22
**Caused-by:** TOOL-dWellOiledMachine-22

No merge bar, no self-test suite and no gate leg ran in this pass, the naming lexicon excepted (`lexicon OK`
for each new function name). The criteria were observed on 2026-12-05 at base `6366befea` by a probe script
in the run's scratch: `purposes.py review` over a scratch git repository under `%TEMP%` holding the fixture
fragments `solo`, `pair-a`, `pair-b` and `long` with their scripts, settings-merge's `load_fragment` imported
and called over fixture fragments, and `points.check_points` over registry copies. The section 7 `New arm:`
lines were written, not run: `test_purposes` and the AC5 cases of `test_points` in
`tools/runtime/selftest.py`, and arm 17b of `tools/settings-merge.py --selftest`; their RED-first
observation and the legs section 7 lists are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-22
- AC1 — `review` printed `derived hook.solo · a Stop hook that refuses a turn end · kit/hooks/solo.js:3`,
  and `none hook.pair-a · kit/hooks/pair.js is shared with hook.pair-b: …` and its `pair-b` twin; no
  `derived hook.pair` line. Over the tree it printed seven shared-script `none` lines, the seven §4 names.
- AC2 — the `long` fragment, whose header sentence is 121 bytes (PINNED, the fixture's), printed
  a `none hook.long` line naming `kit/hooks/long.js:3` and a sentence of that length, over 120, and no
  `derived hook.long` line.
- AC3 — `review --write` with no `--ask` exited 2, the four fragments byte-identical;
  `review --write --ask fixture-ask` wrote `solo`'s sentence and `{"pending": "fixture-ask"}` on `pair-a`,
  `pair-b` and `long`, read back by `json.loads`; a second `review` printed `review — nothing to review · 4 member(s) carry a purpose`.
- AC4 — `load_fragment` raised naming the file for a 121-byte `purpose`, `{"pending": ""}`, `7`, a two-line
  string and a pending object with a second key; a 120-byte string and `{"pending": "TOOL-x-1"}` loaded,
  neither copied into the returned entry.
- AC5 — `check_points` over registry copies with an appended `[[point]]` named `point.fixture` returned
  `[[point]] 16 ('point.fixture') · purpose is not a string of one line and at most 120 bytes` for
  `purpose = 7`, `purpose = { pending = "x" }` and a 121-byte string, and no finding for a 120-byte string.
  A byte count over the tree's own registry measured `point.runtime.cadence`'s purpose at 123 bytes (PINNED at 6366befea);
  shortened to 113, `check_points` over the tree's registry returned no finding. Owed: `points.py check`'s exit codes, the `runtime points registry` leg.
