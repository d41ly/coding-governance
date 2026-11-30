# TOOL-dBoundRoles-25 red-fix 81 — memory hygiene fixed in 9b1f1a11

**Serves:** red-fix TOOL-dBoundRoles-25

- **Leg:** memory hygiene
- **Red line:** memory hygiene's corpus-path check: backlog rows cite the deleted agent-cap hook's path, which resolves to nothing and has no row
- **Files:** .lexicon.conf, help/roles.md, memory/builds/dBoundRoles/README.md, memory/builds/dBoundRoles/build/2026-11-30-build-TOOL-dBoundRoles-19-widen-56.md, memory/builds/dBoundRoles/build/2026-11-30-build-TOOL-dBoundRoles-25-widen-55.md, memory/builds/dBoundRoles/build/2026-11-30-build-TOOL-dBoundRoles-25-widen-57.md, memory/builds/dBoundRoles/spec/2026-10-25-spec-TOOL-dBoundRoles-19.md, memory/builds/dBoundRoles/spec/2026-10-25-spec-TOOL-dBoundRoles-25.md, memory/project/corpus-path-unresolved.txt, memory/project/spec-token-waivers.txt, tools/loop/loop.toml, tools/memory-tree/record-kinds.toml, tools/memory-tree/record_kinds.py
- **Commit:** 9b1f1a1157614bf4030a23cab719bfdaae123f58
- **Rerun:** bash tools/memory-tree/check-memory-hygiene.sh · check 15 clears here and check 25 in the records commit after this one; the full leg is re-run before the bar
- **Caused-by:** TOOL-dBoundRoles-25
