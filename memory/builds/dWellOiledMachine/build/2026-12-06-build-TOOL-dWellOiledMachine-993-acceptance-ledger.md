# TOOL-dWellOiledMachine-993 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-993
**Caused-by:** TOOL-dWellOiledMachine-993

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --suggest resolve_pack_table --as sh.function` printed `OK`). The criteria were
observed on 2026-12-18 at base `ca2142a2f` with this pass's change applied, each through a probe of the changed
code or the checker's own CLI over a scratch fixture.

Folded by M3, no design change:
- S2: the lift's assertion message opens `AC10:`, the arm `check_table_root` already carries, and names both
  the path the shell printed and the table the real resolver wrote.

**Evidences:** TOOL-dWellOiledMachine-993
- AC1 — `git grep -n 'dirname[^|]*hook-packs' -- tools/check-wiring.sh` printed nothing, and
  `grep -c '"$ROOT/.claude/hook-packs.json"' tools/check-wiring.sh` printed `1` (PINNED 2026-12-18).
- AC2 — `bash tools/check-wiring.sh --check` in the tree, and again with `GOV_SETTINGS_JSON` naming a scratch
  copy of `.claude/settings.json`: the 24 lines of the arms packs, spawn, scratch, spec-audit, recall and card,
  each cut by the criterion's sed, were identical, `diff` printing nothing (PINNED 2026-12-18). The copy was
  named `settings-copy.json`, so the cut also dropped ` in <path>settings-copy.json…`. Both runs carry the same
  two `UNWIRED  packs` lines (the stall-recorder witness row and breaker-gate's `breaker-open` rule), which
  read alike at base and are not this unit's.
- AC3 — `check_table_root`, called directly from a probe over a scratch root with the selftest's pinned
  fixture fragment, passed with no SKIP line; over a scratch copy of the script and checker whose
  `resolve_pack_table` body prints `$(dirname -- "$(settings_json)")/hook-packs.json`, it failed
  `AC10: check-wiring.sh's resolve_pack_table printed '<t>/config/hook-packs.json' (exit 0), not the pack
  table settings-merge wrote, <t>/.claude/hook-packs.json` (PINNED 2026-12-18). Arm 17's lift, run by a probe
  with both stubs over the tree's own settings, printed `Workflow` for `spec-audit-optin.js` with the stub at
  `.claude/hook-packs.json` and nothing with it at a missing path. The full `settings-merge.py --selftest` run
  is the `settings-merge selftest` leg, owed to the close.
- AC4 — from a `git clone -q --shared` of the tree at `C:/Temp/p993`, `bash <tree>/tools/check-wiring.sh
  --check` printed `UNWIRED  spec-audit — tools/workflows/spec-audit-optin.js present but the PreToolUse entry
  …` with the table's `spec-audit-optin` row removed, and `ok       spec-audit — PreToolUse entry wired in
  .claude/settings.json (matcher 'Workflow')` with it in place (PINNED 2026-12-18).
- AC5 — `grep -c "beside the settings" help/runtime.md` printed `0`, and
  `grep -c "whatever settings file .GOV_SETTINGS_JSON. names" help/runtime.md` printed `1` (PINNED 2026-12-18).

**Owed to the close (M6):** the RED-first observation of the three new arms §7 declares, the DW10 case
`DW993 AC2` and the moved `FH16 AC9` case in `tools/check-wiring.test.sh`, and `check_table_root`'s lift in
`tools/settings-merge.py`; and the legs §7 names, `check-wiring self-test` and `settings-merge selftest` among
them.
