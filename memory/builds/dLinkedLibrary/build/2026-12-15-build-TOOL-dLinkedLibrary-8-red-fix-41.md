# TOOL-dLinkedLibrary-8 red-fix 41 — python reads (a name never bound, an import outside its guard) fixed in d1df0f2d

**Serves:** red-fix TOOL-dLinkedLibrary-8

- **Leg:** python reads (a name never bound, an import outside its guard)
- **Red line:** py-reads: RED params · tools/memory-tree/adopt_program.py#check_census_plant · budget · undeclared site (1 measured, 0 kept)
- **Files:** memory/guides/SESSION-KICKOFF.md, tools/gate-legs.json, tools/govkit/registry.toml, tools/memory-tree/adopt_program.py, tools/memory-tree/kit.toml, tools/memory-tree/library_views.py, tools/memory-tree/research_returns.py, tools/playbook/code_enrich.py, tools/playbook/kit.toml
- **Commit:** d1df0f2d9ec5e7d879a38b069648077d82c6850b
- **Rerun:** the leg's own command, `py_reads.py`, exits 0 with `params · 131 hits, 128 kept rows, 0 unlisted, 0 stale` and no guard red (PINNED, at d1df0f2d). The changed signatures were exercised: eight adopt_program plants, library_views research, research_returns kind-line and `code_enrich.py --write` each exit 0. The reds came from units 7, 8, 9, 10, 13 and 52
- **Caused-by:** TOOL-dLinkedLibrary-8
