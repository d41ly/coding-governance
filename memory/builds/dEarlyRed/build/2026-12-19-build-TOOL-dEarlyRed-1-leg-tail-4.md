# TOOL-dEarlyRed-1 leg-tail 4 — brief-recorded failed in run unattended-17977046880528976906-1668

**Serves:** leg-tail TOOL-dEarlyRed-1

- **Leg:** brief-recorded
- **Hash:** 74829aaaf8b3d58ceee1e19f7cf13c44f0aab456
- **Run:** unattended-17977046880528976906-1668
- **Sha:** 3f56e650460088422d77b99ebcc239a14e67f822
- **Cause:** run:dEarlyRed

```
# run-gates | leg brief-recorded | exit 1
brief-recorded: graded 1765 closed unit(s) · 103 build(s) skipped by the 2026-09-06 cutoff · 64 build(s) with no pinned run BASE · 1753 unit(s) unbuilt-in-range · 0 unit(s) built after their run finished, not graded · 0 unit(s) built under a finished claim HEAD does not bear out, graded · 0 unit(s) whose earliest commit fell after their run finished and a later one inside a live run, graded at the later · 0 unit(s) built before their run, not graded · range 2ba36025..3f56e650 · 74 waivers not judged
brief-recorded: the record surface excluded from build-commit selection was: <build folder> <every build's BACKLOG.md and README.md> memory/map/generated:tools/codebase-map/gen_map.py memory/LIVE.md:tools/memory-tree/gen_build_index.py memory/ledger:tools/memory-tree/gen_build_index.py memory/views:tools/memory-tree/gen_build_index.py memory/backlog:tools/memory-tree/gen_build_index.py memory/backlog:tools/memory-tree/backlog.py memory/gotchas/INDEX.md:tools/memory-tree/gotchas.py memory/project/code-purpose-pending.txt:tools/playbook/code_enrich.py .governance/policy.json:tools/policy/policy.py .claude/settings.json:tools/policy/policy.py .claude/agents:tools/roles/render_agents.py .claude/roles.json:tools/roles/render_agents.py tools/run-gates/../gate-legs.json:tools/run-gates/leg_factory.py memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md:tools/memory-tree/gen_build_index.py memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md:tools/memory-tree/asbuilt_view.py memory/DECISIONS.md memory/project/readme-contract.txt 
brief-recorded: 0 violation(s) waived by memory/project/brief-recorded-waiver.txt: none
brief-recorded FAILED — a CLOSED unit's build commit records no usable brief:
  TOOL-dEarlyRed-10 — BUILT at 9766d78c96 with NO brief row in memory/builds/dEarlyRed/RUN.md at that commit; nothing on disk records what the agent that built it was handed
  TOOL-dEarlyRed-12 — BUILT at 9b57870a8b with NO brief row in memory/builds/dEarlyRed/RUN.md at that commit; nothing on disk records what the agent that built it was handed
  TOOL-dEarlyRed-13 — BUILT at 928771b0f3 with NO brief row in memory/builds/dEarlyRed/RUN.md at that commit; nothing on disk records what the agent that built it was handed
  TOOL-dEarlyRed-8 — BUILT at 9e285b3fc7 with NO brief row in memory/builds/dEarlyRed/RUN.md at that commit; nothing on disk records what the agent that built it was handed
  TOOL-dEarlyRed-9 — BUILT at 3a27b82673 with NO brief row in memory/builds/dEarlyRed/RUN.md at that commit; nothing on disk records what the agent that built it was handed
```
