# TOOL-dWellOiledMachine-93 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-93
**Caused-by:** TOOL-dWellOiledMachine-93

This pass ran no merge bar and no self-test suite. The only gate it ran was the naming lexicon:
`python tools/lexicon/lexicon.py --check` printed `lexicon OK`, and
`--suggest read_spec_arm_lines --as py.function` printed `OK`. The pass started from base `684c6e918`. Each criterion
was observed on 2026-12-17 with this pass's change applied, by a direct probe of the changed code or by the unit's
own CLI.

Departures: three deviation records.
- 932: the Gates pattern is a gated copy of the checker's `arm_walk` block, not a move.
- 933: the arm paths join in the `spec-head` leg reader `extract_spec_head`, which `parse_spec_text` reads through.
- 934: the re-render touched `memory/builds/dOrderedCharter/README.md`, not dDeclaredLoop's.

Folded by M3: S4's citation of `DRIVER_STEPS` was stale. The sentence is the unattended branch of that ternary,
edited in place.

Owed to the main loop at the close:
- The §7 arm `tools/check-spec-tokens.test.sh` (case `TOOL-dWellOiledMachine-93 AC3`) must be observed RED and
  then GREEN. Its staged break makes `read_spec_writes` return arm paths.
- The `arm_walk` row of `tools/lib/resolve-python.test.sh` must hold the new copy in `design_lib.py`.

**Evidences:** TOOL-dWellOiledMachine-93
- AC1 — `python -c` — the probe imported `design_lib` and read spec 68's text. `read_spec_writes` does not hold
  `tools/runtime/selftest.py`, and `read_spec_arm_lines` returns that suite's `New arm:` line. It also returns `[]` for a
  text with no Gates heading, and reads a CRLF text the same as an LF one.
- AC2 — `python tools/memory-tree/gen_build_index.py --write` — after the re-render, step 8 of this build's build
  order (`TOOL-dWellOiledMachine-13`, `TOOL-dWellOiledMachine-68`) reads `no`, where it read `yes` before.
- AC3 — `python tools/check-spec-tokens.py` — run from a scratch fixture repository under `%TEMP%`, built the way
  `check-spec-tokens.test.sh`'s `scratch` builds one, with `SPEC_GUARD_LEGS_CUTOFF` armed. `guarded leg` is guarded on
  `tools/x/`, the leg line omits it, Files touched names `tools/y/other.sh`, and §7 carries
  `New arm: tools/x/thing.sh · covers AC1 AC9 · a dangling id · none`. The checker printed no `[guards]` hit and printed
  the `[covers]` hit for AC9. Patched in process with `read_spec_writes` returning arm paths, it printed
  `[guards] guarded leg <- tools/x/thing.sh`. Patched with `read_spec_arm_lines` returning `[]`, its covers line read
  no arm line. The probe did not run the checker as it stood before this unit.
- AC4 — `python tools/memory-tree/gen_build_index.py --check` — exited 0 after S5's re-render.
- AC5 — `grep -n "New arm" tools/workflows/unattended-unit.js` — printed the `--dispatch` sentence. It names every
  `New arm:` suite path beside the Files touched paths.
- AC6 — `python tools/codebase-map/gen_map.py --check` — exited 0, and
  `grep -c "read_spec_arm_lines" memory/map/generated/symbols.json` printed 1 (PINNED 2026-12-17).
