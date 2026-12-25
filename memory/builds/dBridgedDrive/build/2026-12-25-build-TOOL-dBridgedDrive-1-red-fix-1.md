# TOOL-dBridgedDrive-1 red-fix 1 — python reads (a name never bound, an import outside its guard) fixed in d4a23f63

**Serves:** red-fix TOOL-dBridgedDrive-1

- **Leg:** python reads (a name never bound, an import outside its guard)
- **Red line:** py-reads: RED guard · process-monitor census selftest · tools/memory-tree/id_grammar.py is imported and outside its guard
- **Files:** memory/guides/SESSION-KICKOFF.md, tools/gate-legs.json, tools/govkit/registry.toml
- **Commit:** d4a23f6398ca37ca71ab3a342be7ec6b260a3274
- **Rerun:** python tools/run-gates/py_reads.py: exit 0 and no `RED guard` line at d4a23f63, where 129bc7c5 printed ten · as stated
- **Caused-by:** TOOL-dBridgedDrive-1
