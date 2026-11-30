# TOOL-dBoundRoles-11 red-fix 89 — drift-audit records fixed in 4db732dd

**Serves:** red-fix TOOL-dBoundRoles-11

- **Leg:** drift-audit records
- **Red line:** cutoff_keys_armed 40 40 OVER PIN 39 — gateable (python tools/drift-audit/drift_report.py --check at 78dbe002f, exit 1)
- **Files:** memory/builds/dBoundRoles/README.md, memory/builds/dBoundRoles/build/2026-11-29-build-TOOL-dBoundRoles-11-widen-24.md, memory/builds/dBoundRoles/spec/2026-10-25-spec-TOOL-dBoundRoles-11.md, memory/project/drift-pins.txt
- **Commit:** 4db732dd6c14663aaab23fe2d5be7a09b94fcabe
- **Rerun:** the drift-audit records leg alone through run-gates at 4db732dd6 — cutoff_keys_armed 40 40 ok (pin 40); the leg still red on the drift-baselines finding the second fix removes
- **Caused-by:** TOOL-dBoundRoles-11
