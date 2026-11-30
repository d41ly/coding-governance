# TOOL-dBoundRoles-16 red-fix 88 — python reads (a name never bound, an import outside its guard) fixed in 4a424976

**Serves:** red-fix TOOL-dBoundRoles-16

- **Leg:** python reads (a name never bound, an import outside its guard)
- **Red line:** py-reads: RED guard · build-index selftest · tools/workflows/replay_scorer.py is imported and outside its guard
- **Files:** memory/builds/dBoundRoles/README.md, memory/builds/dBoundRoles/build/2026-11-30-build-TOOL-dBoundRoles-16-red-fix-87.md, memory/builds/dBoundRoles/build/2026-11-30-build-TOOL-dBoundRoles-25-red-fix-86.md, memory/builds/dBoundRoles/spec/2026-10-25-spec-TOOL-dBoundRoles-16.md, memory/builds/dBoundRoles/spec/2026-10-25-spec-TOOL-dBoundRoles-25.md, memory/guides/SESSION-KICKOFF.md, tools/gate-legs.json, tools/memory-tree/kit.toml, tools/playbook/kit.toml
- **Commit:** 4a424976da4c8c96b294b2efcffe0cc7d6843bea
- **Rerun:** python tools/run-gates/py_reads.py · exit 0, 129 kept rows, 0 unlisted
- **Caused-by:** TOOL-dBoundRoles-16
