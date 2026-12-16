# TOOL-dLinkedLibrary-70 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-70
**Caused-by:** TOOL-dLinkedLibrary-70

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-13 from base
`4f738225534e48fd0ac8bdc1d54f4d76405be028` under `python` (3.12) and Git Bash's `bash`, over scratch targets
under `%TEMP%/rl70a` and `%TEMP%/rl70b`. Every line marked OWED is the main loop's at the close, as are the legs
of the spec's Gates section; the spec's Gates section declares no `New arm:`, so no RED-first observation is owed.

**Evidences:** TOOL-dLinkedLibrary-70
- AC1 — `python -I tools/govkit/steps/retire_reuse_lookup.py up <target>` — a scratch probe built each target
  with `map_lib.py`, `house_index.py` and both lookup files in `codebase-map`, wrote the two confs the criterion
  spells under `%TEMP%/rl70a` and `%TEMP%/rl70b`, and ran `up`, then `witness`. At the tip each conf's bytes
  equalled its input with `reuse_lookup.py` replaced by `house_index.py` on its second line alone, compared in
  `python`; `bash -c '. ./.unattended.conf; printf %s "$MAP_CLI"'` printed `codebase-map/house_index.py` for
  each; and `witness` exited 0 printing "applied" for each. Red at base: `up` re-pointed the first conf's first
  line and left its `export` line naming the lookup, left the second conf unchanged, bash read the lookup in
  both, and `witness` exited 1 naming `.unattended.conf`. A further `python -I` probe found
  `tools/govkit/steps/retire_reuse_lookup.py#render_conf` returning a BOM-led conf whose lookup line a later
  blank `MAP_CLI` overrides byte for byte, re-pointing a single-quoted last assignment with a trailing comment
  and no final line end while keeping a non-UTF-8 byte and a CRLF on an earlier line, and
  `tools/govkit/steps/retire_reuse_lookup.py#read_map_cli` reading the last assignment past a BOM and a CR line
  end. OWED: `govkit selftest` (its lookup-step- cases, check_retire_reuse_step (TOOL-dLinkedLibrary-115)),
  `govkit refusal join`, `govkit acceptance matrix`, `recall floor arms`, `memory hygiene` and
  `spec tokens (a spec's own names resolve)`, the legs of the spec's Gates section, at the close.
