# TOOL-dWellOiledMachine-71 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-71
**Caused-by:** TOOL-dWellOiledMachine-71

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon. The criteria
were observed on 2026-12-06 at base `6c318bcb4` with this pass's change applied, by `tools/settings-merge.py`
run from the repository root over scratch settings files outside the tree, and by probes of the changed
functions. The section 7 `New arm:` lines were written, not run: their RED-first observation, and the legs
section 7 lists, are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-71
- AC1 — `--fragment tools/unattended/stop-guard.fragment.json` then `--fragment
  tools/hooks/format-guard.fragment.json` into one scratch `settings.json`: the scratch `hook-packs.json`
  lists both Stop rows and the Stop entry's matcher reads `*`.
- AC2 — the same two calls, and one call naming both fragments into a second scratch file: `cmp` finds both
  `hook-packs.json` and both `settings.json` byte-identical, and the Stop rows read `format-guard, stop-guard`,
  each ending in `fragment` (`tools/hooks/format-guard.fragment.json`, `tools/unattended/stop-guard.fragment.json`).
  The selftest arm 7c's sequence, run as a probe through the module with the base's `set_pack_rows` swapped
  in, read `stop-guard, format-guard` and two differing tables, so the arm reds against the base. Owed: the
  settings-merge selftest (arm 7c, and arms 7 and 7b re-pinned to name order).
- AC3 — `--unwire --fragment tools/hooks/format-guard.fragment.json` on that table left the `stop-guard` row
  alone, and `--check --fragment tools/unattended/stop-guard.fragment.json` exited 0.
- AC4 — `grep -n "keeps every other kit" WIRE-INTO-PROJECT.md help/runtime.md` prints the §3c step 4 line,
  the §5 SessionStart block's paragraph, the §5 spawn-guard step, the line under "The hooks ship ONE copy
  each" block, and the help page's "Hook packs" paragraph; the usage anchors on the edited help line are
  byte-unchanged.
- AC5 — this tree's table re-rendered by one `settings-merge.py` call with a `--fragment` per tracked
  `*.fragment.json` (17 rows DERIVED from `git ls-files '*.fragment.json'`, each event's row order unchanged, every row gaining `fragment`, the events map
  by name; `.claude/settings.json` byte-unchanged); `measure_hook_entries`, lifted from the adopter and run
  with `ROOT` at the tree, reads PostToolUse 1, SessionStart 1, and over a fixture row carrying its
  `fragment` path reads 1 where the base function reads 2. Owed: `bash tools/process-monitor/adopt-process-monitor.sh
  --check` itself (a gate leg) and `adopt-process-monitor.test.sh`'s new `test_pack_row_fragment_path_*` arm.
- AC6 — `matcher` — the adopter's flatten-and-split, run over the re-rendered table, starts every unattended
  row's line at `{"matcher":`, with `fragment` last. Owed: `bash tools/unattended/adopt-unattended.sh --check`
  itself (a gate leg).
