# TOOL-dWellOiledMachine-1 leg-tail 1 — brief-recorded failed in run unattended-17977991773179434060-1465681

**Serves:** leg-tail TOOL-dWellOiledMachine-1

- **Leg:** brief-recorded
- **Hash:** 8bbccb9a1de371a6f4608c9cad434e15f6d72ed3
- **Run:** unattended-17977991773179434060-1465681
- **Sha:** 1ed6a65b36b840c54ead89c64839c3ae529eaf04
- **Cause:** run:dWellOiledMachine

```
# run-gates | leg brief-recorded | exit 1
brief-recorded: graded 1950 closed unit(s) · 103 build(s) skipped by the 2026-09-06 cutoff · 64 build(s) with no pinned run BASE · 1809 unit(s) unbuilt-in-range · 0 unit(s) built after their run finished, not graded · 0 unit(s) built under a finished claim HEAD does not bear out, graded · 0 unit(s) whose earliest commit fell after their run finished and a later one inside a live run, graded at the later · 0 unit(s) built before their run, not graded · range 5de5f342..1ed6a65b · 84 waivers not judged
brief-recorded: the record surface excluded from build-commit selection was: <build folder> <every build's BACKLOG.md and README.md> memory/map/generated:tools/codebase-map/gen_map.py memory/LIVE.md:tools/memory-tree/gen_build_index.py memory/ledger:tools/memory-tree/gen_build_index.py memory/views:tools/memory-tree/gen_build_index.py memory/backlog:tools/memory-tree/gen_build_index.py memory/backlog:tools/memory-tree/backlog.py memory/gotchas/INDEX.md:tools/memory-tree/gotchas.py memory/project/code-purpose-pending.txt:tools/playbook/code_enrich.py .governance/policy.json:tools/policy/policy.py .claude/settings.json:tools/policy/policy.py .claude/agents:tools/roles/render_agents.py .claude/roles.json:tools/roles/render_agents.py tools/run-gates/../gate-legs.json:tools/run-gates/leg_factory.py memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md:tools/memory-tree/gen_build_index.py memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md:tools/memory-tree/asbuilt_view.py memory/DECISIONS.md memory/project/readme-contract.txt 
brief-recorded: 43 violation(s) waived by memory/project/brief-recorded-waiver.txt: TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-1000 TOOL-dWellOiledMachine-1002 TOOL-dWellOiledMachine-1003 TOOL-dWellOiledMachine-1004 TOOL-dWellOiledMachine-1005 TOOL-dWellOiledMachine-1006 TOOL-dWellOiledMachine-1007 TOOL-dWellOiledMachine-1008 TOOL-dWellOiledMachine-1009 TOOL-dWellOiledMachine-1010 TOOL-dWellOiledMachine-1011 TOOL-dWellOiledMachine-1012 TOOL-dWellOiledMachine-1013 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-993 TOOL-dWellOiledMachine-997 TOOL-dWellOiledMachine-998 TOOL-dWellOiledMachine-999
brief-recorded FAILED — a CLOSED unit's build commit records no usable brief:
  TOOL-dWellOiledMachine-1019 — BUILT at d2061657f with NO brief row in memory/builds/dWellOiledMachine/RUN.md at that commit; nothing on disk records what the agent that built it was handed
```
