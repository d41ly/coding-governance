# TOOL-dBoundRoles-25 red-fix 85 — govkit acceptance matrix fixed in 5e04a09a

**Serves:** red-fix TOOL-dBoundRoles-25

- **Leg:** govkit acceptance matrix
- **Red line:** FAIL accepted stops: 'agent-cap' 'no-spawn-guard-to-wire' names a file that must EXIST
- **Files:** memory/LIVE.md, memory/builds/dBoundRoles/README.md, memory/builds/dBoundRoles/build/2026-11-30-build-TOOL-dBoundRoles-11-red-fix-82.md, memory/builds/dBoundRoles/build/2026-11-30-build-TOOL-dBoundRoles-96-widen-58.md, memory/builds/dBoundRoles/spec/2026-10-25-spec-TOOL-dBoundRoles-11.md, memory/builds/dBoundRoles/spec/2026-11-25-spec-TOOL-dBoundRoles-96.md, memory/project/record-kinds-legacy.txt, tools/drift-audit/drift_signals.py, tools/hooks/kit.toml, tools/loop/placement.py
- **Commit:** 5e04a09a1f86cc67bc6fa70aa8f4555eed09eb68
- **Rerun:** python tools/govkit/matrix.py · not re-run here, a two-hour leg; the accepted-stops arm now reads must_exist, and the scratch-install and aged-install FAILs take the next fix; the leg runs in the closing bar
- **Caused-by:** TOOL-dBoundRoles-25
