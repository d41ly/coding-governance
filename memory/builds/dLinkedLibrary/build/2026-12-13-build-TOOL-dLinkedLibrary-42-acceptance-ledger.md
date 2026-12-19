# TOOL-dLinkedLibrary-42 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-42
**Caused-by:** TOOL-dLinkedLibrary-42

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-13 from base
`d47f4c326e0718fc8bed7f502100186cb9cd9c6a` under `python3`, each the criterion's own command over scratch
targets under `%TEMP%/rl`, built fresh by the probe. The red half ran the base blob of
`tools/govkit/steps/retire_reuse_lookup.py` beside a copy of `tools/govkit/upgrade_steps.py` in the run's
scratch. Every line marked OWED is the main loop's at the close, as are the legs of the spec's Gates section.

**Evidences:** TOOL-dLinkedLibrary-42
- AC2 — `MAP_CLI=""` — `witness` over a target whose `.unattended.conf` holds `MAP_CLI="tools/codebase-map/house_index.py"` and no such file exited 1 printing `MAP_CLI=tools/codebase-map/house_index.py names no file under the target`; with the file added it exited 0; with `MAP_CLI=""`, with no `.unattended.conf`, and with a value naming another file it exited 0; a value `../house_index.py` refused with exit 1 through `tools/govkit/upgrade_steps.py#check_contained`. Over a target holding both lookup files, `house_index.py` beside them and `MAP_CLI` naming the lookup, `witness` exited 1 before `up`, and 0 after it, the conf re-pointed at `house_index.py` (DERIVED). Red when observed at base: the base blob's `witness` exited 0 over the dangling value (DERIVED). OWED: `govkit selftest` (its lookup-step- cases, check_retire_reuse_step (TOOL-dLinkedLibrary-115)) and `govkit acceptance matrix`.
- AC5 — `WHAT IT DOES NOT CHECK` — `grep -n "WHAT IT DOES NOT CHECK" tools/govkit/steps/retire_reuse_lookup.py` prints a line naming no `TOOL-dLinkedLibrary-42`; at base the same grep's line named it (DERIVED). OWED: `spec tokens (a spec's own names resolve)` and `memory hygiene`.
