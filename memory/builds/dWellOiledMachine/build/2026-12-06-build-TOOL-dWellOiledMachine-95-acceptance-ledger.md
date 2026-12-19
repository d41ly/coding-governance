# TOOL-dWellOiledMachine-95 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-95
**Caused-by:** TOOL-dWellOiledMachine-95

This pass ran no merge bar and no self-test suite. It ran no gate but the naming lexicon either, and it named
nothing new. The pass started from base `b46dae953`. It writes no product path: by S3, unit 95's work is the rev
bumps of spec 90 and spec 93. Those landed as its spec pass at `24ceb3147`, which took spec 90 to rev-8 and spec 93
to rev-4. This pass observes AC1 to AC5 at HEAD on 2026-12-17 and closes the spec. `<BASE>` is the run's pinned
`base:` fact, `1f80ac236`. `<spec 90>` and `<spec 93>` are the two spec files the spec's Files touched names.

The two specs moved after `24ceb3147`, and both read CLOSED now. Spec 90 is at rev-10 and spec 93 is still at rev-4.
Each criterion below was read against the text now in the tree, and every grep still finds what it expects. No
criterion depends on text that a later revision changed.

**Evidences:** TOOL-dWellOiledMachine-95
- AC1 — `awk '/^- \*\*S1\*\*/{p=1} /^- \*\*S2\*\*/{p=0} p' <spec 90>` — printed three lines. They name
  `TOOL-dWellOiledMachine-93` and `NOT BUILT HERE`. Piped to `grep -c read_spec_writes`, the output printed `0`
  (PINNED 2026-12-17).
- AC2 — `git log --reverse --format=%s <BASE>..HEAD | grep -E "TOOL-dWellOiledMachine-(90|95)([^0-9]|$)" | head -1` —
  printed the subject of `24ceb3147`, the amendment commit. That subject opens
  `spec(dWellOiledMachine): TOOL-dWellOiledMachine-95 hands spec 90's S1 whole to unit 93`. So the amendment is
  older than all four of unit 90's build commits, `cd9a7e690`, `01fb6edd9`, `9a3f2457e` and `eba3fa9b6` (DERIVED).
- AC2, second half —
  `git log --format=%s <BASE>..HEAD -- tools/memory-tree/design_lib.py | grep -cE "TOOL-dWellOiledMachine-90([^0-9]|$)"`
  — printed `0`. That count is not over an empty population: the range holds one `design_lib.py` commit, unit 93's
  build `4ab47571e` (PINNED 2026-12-17).
- AC3 — `awk '/^### Files touched/{p=1;next} /^#/{p=0} p' <spec 90> | grep -c "design_lib.py"` — printed `0`. The
  awk range is not empty: it holds 27 lines that carry a backtick path (PINNED 2026-12-17).
- AC4 — `grep -c "prior pass put into it" <spec 93>` printed `0`. `grep -c "Spec 90 takes a rev bump" <spec 93>`
  printed `0` too (PINNED 2026-12-17).
- AC5 — `python tools/memory-tree/gen_build_index.py --check` — exited 0 at HEAD and printed
  `build-index: clean`. This was before the pass edited anything. The pass then set spec 95's status to CLOSED, and
  that flip leaves three renders stale: `memory/LIVE.md`, `memory/backlog/TOOL.md` and this build's `README.md`.
  `--check` exits 1 until they are re-rendered. This dispatch does not declare those paths, so the main loop
  re-renders them.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs that §7 names run at the bar.
