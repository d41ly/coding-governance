# TOOL-dWellOiledMachine-20 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-20
**Caused-by:** TOOL-dWellOiledMachine-20

No merge bar, no self-test suite and no gate leg ran in this pass, the naming lexicon's `--suggest` excepted
(OK for `extract_hook`, `extract_point`, `read_points`, `check_points` and `test_points`). The criteria were
observed on 2026-12-05 at base `5cab7e34c` by the unit's own CLIs over scratch fixtures: `gov_tag.py --fixture
--plant <plant> --set tags.bare-refs=charter-only --set tags.retired-cites=refuse-new` for the four new plants,
and `points.py check` over the tree's registry and over scratch copies. The section 7 `New arm:` lines were
written, not run: the four `adopt-playbook.sh` rows, `test_points` in `tools/runtime/selftest.py` and the
`runtime points registry` leg; their RED-first observations and the legs section 7 lists are owed to the main
loop at the close.

**Evidences:** TOOL-dWellOiledMachine-20
- AC1 — `hook-member` printed `members hook.exp-hook hook.scratch-guard, show: rc=0, check: rc=0`, `show`
  returning the `hook.scratch-guard` tag row at line 2 of the fixture's `tools/corekit/scratch-guard.fragment.json`; the expansion kit's
  fragment drew no `owned` line under the row's `minted = "anywhere"`, and the purpose arm read the `hook` row
  path-only (`4 path-only`), no red naming it. Exit 0.
- AC2 — `point-member` printed `members point.spawn-backends, show: rc=0, check: rc=1`, the check red only at
  `memory/guides/ALPHA.md:11` naming `point.nowhere` (unresolved, and join), and `purpose · 1 graded over 1
  members` with no `lacks purpose` line, which `ROW_TAG_KEYS`'s `"point": "name"` row makes.
- AC3 — `points.py check` over `tools/runtime/points.toml` exited 0 (`15 point(s), 0 adapter(s), 0
  finding(s)`); a copy with a well-formed adapter exited 0; a copy whose adapter names `point.nowhere` exited 1
  naming `[[adapter]] 1 (point.nowhere/fixture)`; a copy holding `point.spawn-backends` twice exited 1 naming
  `[[point]] 16`.
- AC4 — copies whose adapter carries `tenancy = "global"`, `retention = "30"` and `region = "EU West"` each
  exited 1 naming the field.
- AC5 — `layer-point` exited 1 at line 4 of the fixture's `layers.toml`, `point.memory.record-home` unresolved, then
  printed `with its row added: rc=0`; its whole output holds no `point.memory.nowhere`, the `uses` word.
- AC6 — `hook-filename` exited 0, `tags: green · 0 red`, `1 file names not graded`: `hook.sh` is read as a
  file name, `procmon-hook.js` names no registered namespace, and neither in prose is a span.
- AC7 — `grep -n -A16 "runtime points registry" tools/runtime/kit.toml` prints the comment, then the
  `[[gate_leg]]` row with `enforces = ["principle.p16"]`; `leg_factory.py new` wrote it and rendered
  `tools/gate-legs.json` (236 legs (PINNED 2026-12-05)). `leg_factory.py --check` is owed to the close.

## S5 — the seed rows' sources

- `point.spawn-backends`, `point.journal-readers` — purpose: layer-runtime `[extend]`'s "What registers there";
  contract: TOOL-dWellOiledMachine-1 S3 (its S9), TOOL-dWellOiledMachine-16 S7.
- `point.runtime.cadence`, `.reading`, `.grant`, `.install-target`, `point.flow.verdict-backend`, `.release`,
  `.version`, `point.memory.record-home` — purpose: the `[core-points]` row's "What registers there" cell of
  `memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-layer-expansions.md`.
- `point.instruction.name-check` — PLAY-dOrderedCharter-10 S6, which the `layers.toml` header names.
- `point.flow.leg-pack`, `point.memory.live-column`, `point.memory.consult` — PLAY-dOrderedCharter-17, which
  the header names (its section 4: Test's leg-pack point, the LIVE column, layer-library `[consult]`).
- `point.instruction.guard` — the header names no unit; `git log -S point.instruction.guard --
  tools/playbook/layers.toml` finds `ec4f22215`, TOOL-dDeclaredLoop-2, whose S9 declares it.
- Each layer word's `contract` names the layer row declaring it: a probe of `extract_point` over the tree's
  `layers.toml` yielded 13 `declares` spans, every one a row of the registry.

## S6 — the citations the registration arms

The hazard grep re-derived: 46 distinct `point.<seg>` tokens over tracked `.md`, `.py`, `.sh`, `.js`, `.toml`
and `.json`, and `hook.js` 307 times, `hook.fragment` 38, `hook.sh` 29. `gov_tag.py check` is the `tags` leg,
which no pass runs; standing in for it, `extract_citations` over every tracked Markdown file found 5 graded
`hook` or `point` citations outside `memory/builds/` and 436 under it, none graded; each of the 5 names a seeded
row, a registered fragment's hook or a tracked file's base name. No unresolved citation, so no unit is listed
and no ask is filed. The `tags` leg's own reading is owed to the close.
