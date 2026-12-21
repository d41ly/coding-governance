# TOOL-dWellOiledMachine-94 deviation 942 — check-wiring.sh still reads the pack table beside the settings file

**Serves:** deviation TOOL-dWellOiledMachine-94

- **Departs from:** TOOL-dWellOiledMachine-94@rev-6 [§2 S16, S17]
- **Hand-off:** spec-to-code
- **Before:** S16's and S17's Readers lines name `tools/settings-merge.py` (`run`), `tools/govkit/govkit.py` (`run_fragment_merges`), `tools/codebase-map/map_extractors.py` and `tools/runtime/dispatch.js` as the readers of the pack table, re-pointed to `<target root>/.claude/hook-packs.json` whatever the settings path.
- **After:** the pass re-points `settings-merge.py` and `run_fragment_merges` as S16 and S17 state. `tools/check-wiring.sh` also reads the table, by `$(dirname -- "$sj")/hook-packs.json` at `:410`, `:1102` and `:1408`, beside the settings file `GOV_SETTINGS_JSON` names. The Readers lines do not name it, and §4 Files touched does not carry it, so this pass leaves it unchanged. Under the default `.claude/settings.json` the two locations are one path. Under a relocated `GOV_SETTINGS_JSON` the checker reads a table that settings-merge no longer writes.
- **Cause:** builder discovery
- **Reason:** the dispatch declares only the paths Files touched lists, and the main loop's instruction is not to widen it mid-pass. A reader the spec did not name is recorded rather than written.
- **Evidence:** `git grep -n "hook-packs" -- tools/check-wiring.sh` prints `:407`, `:410`, `:1102` and `:1408` at base `24b57d475` (PINNED 2026-12-17).
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-94, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
