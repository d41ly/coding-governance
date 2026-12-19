# TOOL-dWellOiledMachine-24 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-24
**Caused-by:** TOOL-dWellOiledMachine-24

No merge bar and no self-test suite ran in this pass. Each criterion was observed with the unit's own code: the
fixture `python tools/runtime/map_reads.py --fixture`, one scratch repository per plant under `%TEMP%` (a short
`mr-` name), each holding this tree's `.claude/roles.json` and agent files and a committed planted policy file, and
`tools/runtime/map-reads.js` fed each payload on stdin as the dispatcher feeds it, on node a (win32), with this
pass's change applied, from base `7e5060d3b` on 2026-12-16. <!-- PINNED 2026-12-16 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- §4's files touched names `tools/runtime/kit.toml` for "the fragment declared with the kit's others". The kit's
  others are declared by its `include = "**"` engine row and by no row of their own, so the fragment is declared by
  that row and `kit.toml` is unchanged.
- The settings merge rendered only `.claude/hook-packs.json`, one `map-reads` row under `PostToolUse`:
  `.claude/settings.json` already carries the dispatcher's `PostToolUse` entry, matcher `*`, so it is unchanged.
- S2 cites the `memory.project-map` row at `tools/policy/catalogue.toml:1444-1448`; at this base it sits at
  `:1626-1629`, with the same three values and the default `structural-roles`. <!-- PINNED 2026-12-16 -->
- `policy.py get` refuses a scratch repository whose default branch has no commit, so the fixture commits the
  planted policy file on `main` before it feeds a payload.
- S2 names a bounded `policy.py get` without a figure. The bound is 2 s, inside the pack's `budget-ms` of 3000, so a <!-- PINNED 2026-12-16 -->
  slow read takes the default `structural-roles` with its stderr line rather than overrun the pack.
  <!-- PINNED 2026-12-16 -->

## Observations

**Evidences:** TOOL-dWellOiledMachine-24
- The fixture printed `map-reads: PASS — 30 case(s) · 0 failed` and exited 0, in 10s. <!-- PINNED 2026-12-16 -->
- AC1 — `--plant builder-reads` under `structural-roles`: the journal gained exactly one `map-read-outside-slice`
  line carrying `session=fx-builder-reads`, `role=gov-builder` and `slice=structural-roles`, no value holding
  `gov_map`, and the pack exited 0. A direct probe with `GOV_ACT=act-fx-1` wrote `act=act-fx-1` beside the session,
  and one matched call through the pack took 0.84s. <!-- PINNED 2026-12-16 -->
- AC2 — `--plant spec-writer-reads` wrote no line; `--plant every-role` wrote none for `gov-builder`;
  `--plant owner-only` wrote one for `gov-spec-writer`; `--plant unknown-role` wrote one for `stub-role`.
  <!-- PINNED 2026-12-16 -->
- AC3 — `--plant three-reads` under `owner-only`: `python map_reads.py count` printed
  `map reads outside a slice — 0` over the empty journal, then `map reads outside a slice — 3 · gov-builder 2 ·
  gov-skeptic 1`. A direct probe over a journal holding a line `read_journal` refuses counted 3 and printed
  `journal — unreadable · runtime.log · 1 line(s)` on stderr. <!-- PINNED 2026-12-16 -->
- AC4 — `--plant main-loop` and `--plant not-map` wrote no line and the pack exited 0; `--plant bad-payload` exited
  0 with one stderr line. <!-- PINNED 2026-12-16 -->
- AC5 — `grep -n "memory.project-map\|map reads outside a slice" runtime.md` in `help/` printed lines 893, 900,
  903, 916 and 919. <!-- PINNED 2026-12-16 -->

## Owed to the close

- The `New arm:` on `tools/runtime/map_reads.py`, the selftest's `test_map_reads`: RED with `check_map_in_slice`
  stubbed to answer inside and with `MAP_CALL_RE` emptied, GREEN restored. Not observed in this pass.
- §7's legs: `spec tokens`, `memory hygiene`, `check-wiring self-test`, `runtime selftest` and
  `runtime points registry`. Only `lexicon naming predicates` ran here, exit 0. <!-- PINNED 2026-12-16 -->

## Fix pass — the `docs` leg's UNDOCUMENTED hook:map-reads

The pass legs over `7e5060d3..8cdecdcc` printed `docs: UNDOCUMENTED hook:map-reads`. This fix pass, from base
`04fbe8cb6`, added one `<!-- usage: hook:map-reads d582f544 -->` anchor on the line of `help/runtime.md` that
names the `map-reads` pack, and wrote nothing else. <!-- PINNED 2026-12-16 -->

- `docs_leg.read_hook_usage` reads the fragment's row as `PostToolUse` on `Bash|PowerShell`, and
  `derive_usage_fingerprint` derives `d582f544` for it, the same figure `hook:procmon-report` carries over the same
  event and matcher. The same probe derives `bdb587b4` for `hook:inflight-admit`, the figure its anchor already
  holds. <!-- PINNED 2026-12-16 -->
- `docs_leg.read_page_anchors` over `help/runtime.md` finds one `hook:map-reads` anchor, at line 897, fingerprint
  `d582f544`. <!-- PINNED 2026-12-16 -->
- Owed to the close: the `docs` leg itself, read for no `UNDOCUMENTED hook:map-reads` line. Run as the leg from
  `tools/`, it refused before grading with `module-export key reader ... will not load`, at its surface-class
  loader, so no leg verdict was seen here. <!-- PINNED 2026-12-16 -->
