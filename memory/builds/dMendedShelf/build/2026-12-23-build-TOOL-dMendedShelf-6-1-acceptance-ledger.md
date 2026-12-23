# TOOL-dMendedShelf-6 — acceptance ledger

**Serves:** log TOOL-dMendedShelf-6
**Made-by:** lease-dMendedShelf
**Caused-by:** TOOL-dMendedShelf-6
**Origin:** written

Observed by the gov-builder pass on node d, 2026-12-23, over base `eb41998868`, each probe importing
`tools/codebase-map/selftest.py` and calling one arm alone from the worktree root, the remedy arm over a
fresh temporary directory. No gate, suite or bar ran in the pass: the codebase-map kit selftest whole
and the new arm's RED-first observation are the main loop's at the close.

**Evidences:** TOOL-dMendedShelf-6
- AC1 — `test_js_probe_against_the_lexicon` — at BASE it raised naming `renderHarnessPrompt` and `renderSlots` in both `tools/workflows/unattended-build.js` and `tools/workflows/unattended-build.template.js`; at the tip it raises nothing, and the `gen_map.py --write` render adds exactly those four rows to `memory/map/generated/symbols.json` and drops none.
- AC2 — `test_remedy_paths_are_real` — at BASE it raised `--check did not read the old-spelled map README as stale` with `README.md is authored — not rendered` on stdout; at the tip it raises nothing, its authored half reading that line under `--check` with exit 0 and the README surviving `--write` byte for byte, its past-render half reading `STALE:` naming the README and `--write` restoring today's render.
- AC3 — `grep -n "regular-expression literal" tools/codebase-map/map_lib.py` — prints the `scan_js_definitions` docstring's line naming the ceiling, beside the helper's and `enumerate_exports`' own.
