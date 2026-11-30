# TOOL-dBoundRoles-11 red-fix 82 — drift-audit records fixed in 4db732dd

**Serves:** red-fix TOOL-dBoundRoles-11

- **Leg:** drift-audit records
- **Red line:** drift-audit: cutoff_keys_armed reads 40 against its pin 39, the 40th armed key FORK_RECORD_CUTOFF
- **Files:** memory/builds/dBoundRoles/README.md, memory/builds/dBoundRoles/build/2026-11-29-build-TOOL-dBoundRoles-11-widen-24.md, memory/builds/dBoundRoles/spec/2026-10-25-spec-TOOL-dBoundRoles-11.md, memory/project/drift-pins.txt
- **Commit:** 4db732dd6c14663aaab23fe2d5be7a09b94fcabe
- **Rerun:** python tools/drift-audit/drift_report.py --check · still red at this commit on non_terminal_specs_cited_by_product_source (PLAY-dClosedLoop-1 through namespaces.toml); exit 0 once the next fix excludes that registry
- **Caused-by:** TOOL-dBoundRoles-11
