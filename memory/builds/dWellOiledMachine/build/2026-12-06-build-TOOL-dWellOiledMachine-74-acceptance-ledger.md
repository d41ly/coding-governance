# TOOL-dWellOiledMachine-74 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-74
**Caused-by:** TOOL-dWellOiledMachine-74

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --check`, OK). The criteria were observed on 2026-12-13 (PINNED 2026-12-13) at
base `0cd1cefe5` with this pass's change applied, from the worktree root, by the runtime kit's own fixture
(`supervise.py --fixture --plant <case>`, a scratch install under the host temp directory) and by direct `node`
and `grep` probes of the harnesses.

Folded by M3, no design change:
- §4's evidence cites tier2-review's verifier labels as `verify:ids-<first>-<last>`; at this base they are
  `verify:batch-<n>` (TOOL-dFairHearing-4), which encode only a batch number, so the wrong-input case stands as
  the spec states it.
- Every spawn whose prompt was written inline in its `agent(` call (the review harness's verify batches, the build
  harness's spec writers, spec commit, round record and disposal) renders its prompt once into a constant first,
  so the print is taken over the very input it spawns with; the review harness's verify prompt is
  `renderVerifyPrompt(group, gi)`.
- `pending` and a deferral's `key` keep the label without the print: they name a site for the caller, and the
  store keys by the spawn's label, which carries it.
- The two harness suites' stub runners read the label the print joins, and the AC2 arm sits in
  `tier2-review.test.sh`, neither path in this pass's declared write set. The pass's `--dispatch --writes` for both
  was refused by check 49 (the spec-token checker red on the build's packet byte compare, a tree-wide red), so the
  change is handed to the main loop as a patch, not written.

**Evidences:** TOOL-dWellOiledMachine-74
- AC1 — `grep -n "function deriveFnv1a"` over the six carriers printed one definition each, every one inside its
  `gov_returns_js` block (tools/runtime/returns-block.js@b0626581:35, both review harness copies :612, both build harness copies :676,
  tools/workflows/unattended-unit.js@615a71fd:149), and none at tier2-review's former `:39`. The block between the two markers, line endings
  folded, hashed identically (`612cc15c…`) in all six; the parity leg itself is owed to the close.
- AC2 — a `node` runner evaluating `unattended-unit.js` with a counting `agent()`: a null agent spawned under
  `tBFix · A-tBFix-1 · build #459c6212`; `returns` holding that label spawned 0 and returned the kept sha; holding
  the label under `#00000000` and the bare label spawned exactly once, labelled `… build #459c6212`; a moved
  `specPath` spawned under `#18c1fcb1`. The same arm over HEAD's harness printed FAIL on both kept rows.
- AC3 — `python supervise.py --fixture --plant relaunch-changed-input`, run as `tools/runtime/supervise.py` from
  the worktree root: `ok · 74 AC3 the first launch
  spawns three lenses and three verify batches, each stored under its input print`, `ok · 74 AC3 the relaunch
  respawns only the verify batch whose findings moved, under a new print`, `PASS — 0 failed`; `--plant
  relaunch-returns` stays `PASS — 0 failed`.
- AC4 — `grep -n "wrong input" help/runtime.md` printed line 925, the persisted-returns section's paragraph naming
  the case and the input print that keys it; the site bullet above it names `<label> #<print>`.
- Beside them: a `node` probe of the rendered review harness over a diff run completed with 13 spawns, each label
  ending ` #<8 hex>`; relaunched with those returns it spawned only `resume:checklist`, whose stub returned
  nothing; with `find:seams`'s kept return changed it spawned `resume:checklist`, `verify:batch-3` and `synth`.

Owed to the main loop at the close:
- the test patch `dm74-tests.patch` this pass handed back: both suites' runners strip ` #<print>` from a label, and
  `tier2-review.test.sh`'s unit runner carries the AC2 arm; without it the DM8 AC5 kept row reds.
- the `New arm:` lines' RED-first observations: `tier2-review.test.sh` (AC2) against 8 S5's label-only read, and
  `supervise.py` (AC3) against a block whose read ignores the print.
- the legs §7 names, `runtime returns block parity` among them.
