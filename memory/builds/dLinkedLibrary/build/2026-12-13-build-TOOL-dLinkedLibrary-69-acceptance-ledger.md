# TOOL-dLinkedLibrary-69 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-69
**Caused-by:** TOOL-dLinkedLibrary-69

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-13 from base
`c583132c351a1946a7a1e125cce1b15df4c4f782` under `python` (3.12) and Git Bash's `bash`, over scratch files and
targets under `%TEMP%/rl69`. The red halves ran the base's `tools/govkit/steps/retire_reuse_lookup.py`, read by
`git show` into a scratch copy beside the tip's `upgrade_steps.py` and `govkit.py`, over the same targets. Every
line marked OWED is the main loop's at the close, as are the legs of the spec's Gates section; the spec's Gates
section declares no `New arm:`, so no RED-first observation is owed.

**Evidences:** TOOL-dLinkedLibrary-69
- AC1 — `read_map_cli` — a `python -I` probe loaded the step by its path and called
  `tools/govkit/steps/retire_reuse_lookup.py#read_map_cli` on each text the criterion names, a single-quoted
  lookup value, an `export` line with a trailing comment, `MAP_CLI=""` followed by `# left blank`, and two
  assignments; each result equalled what `bash -c '. <file>; printf %s "$MAP_CLI"'` printed for the same text
  written under `%TEMP%/rl69/ac1`, and each text with a leading BOM, with CRLF line ends, and with both returned
  the same result. A text assigning no `MAP_CLI` returned None. OWED: `spec tokens (a spec's own names resolve)`
  and `memory hygiene`.
- AC2 — `export MAP_CLI="reuse_lookup.py"` — `python tools/govkit/steps/retire_reuse_lookup.py witness` over a
  target under `%TEMP%/rl69/ac2` holding the map kit's `map_lib.py` and `house_index.py` in `codebase-map` and no
  lookup file exited 1 printing `.unattended.conf names the lookup in MAP_CLI: not applied` where the conf read
  that line, and exited 0 printing "applied" where it read `MAP_CLI="codebase-map/reuse_lookup.py"` followed by
  `MAP_CLI=""`. Red at base: the base step printed "applied" and exited 0 over the `export` conf, and exited 1
  naming `.unattended.conf` over the overridden one. OWED: `govkit selftest` (its lookup-step- cases, check_retire_reuse_step (TOOL-dLinkedLibrary-115)), `govkit refusal join` and
  `govkit acceptance matrix`, the legs of the spec's Gates section, at the close.
