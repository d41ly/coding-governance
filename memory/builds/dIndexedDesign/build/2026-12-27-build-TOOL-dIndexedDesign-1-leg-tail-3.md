# TOOL-dIndexedDesign-1 leg-tail 3 — roles catalogue failed in run unattended-17983812595974444880-294053

**Serves:** leg-tail TOOL-dIndexedDesign-1

- **Leg:** roles catalogue
- **Hash:** 05bf62d45b35a9e0ff93ed5e767cffdb6f499af4
- **Run:** unattended-17983812595974444880-294053
- **Sha:** 6fcd3feb61b798328003330abfd1422e12650724
- **Cause:** run:dIndexedDesign

```
# run-gates | leg roles catalogue | exit 1
roles: memory/builds/dIndexedDesign/prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-reuse-scout-brief.md: R16 — the work order carries no gov:handoff marker line; render it with handoff.py render, whose marker names the item it was cut for
roles: note: no loop kit prints its row kinds, so each stage row's receives and returns are graded by the seg shape alone: its upstream.py kinds answered no kind: upstream.py: error: argument verb: invalid choice: 'kinds' (choose from 'rows', 'join')
BUDGET WARN — role-body · tools/roles/agents/gov-architect.agent.md · 10928 bytes over 10682 · budgets.enforce is warn
gate-warn	size	tools/roles/agents/gov-architect.agent.md	role-body · 10928 bytes over 10682
BUDGET WARN — role-body · tools/roles/agents/gov-builder.agent.md · 14641 bytes over 14019 · budgets.enforce is warn
gate-warn	size	tools/roles/agents/gov-builder.agent.md	role-body · 14641 bytes over 14019
BUDGET WARN — role-body · tools/roles/agents/gov-spec-writer.agent.md · 31914 bytes over 29265 · budgets.enforce is warn
gate-warn	size	tools/roles/agents/gov-spec-writer.agent.md	role-body · 31914 bytes over 29265
BUDGET WARN — role-body · tools/roles/agents/gov-synthesizer.agent.md · 15004 bytes over 14738 · budgets.enforce is warn
gate-warn	size	tools/roles/agents/gov-synthesizer.agent.md	role-body · 15004 bytes over 14738
BUDGET WARN — role-body · tools/roles/agents/gov-tester.agent.md · 15151 bytes over 15071 · budgets.enforce is warn
gate-warn	size	tools/roles/agents/gov-tester.agent.md	role-body · 15151 bytes over 15071
roles: graded 12 roles, 1 role units, 14 workflows (by kind experiment=2, panel=2, per-unit=2, single=7; 6 unit tag(s) resolved), 17 stage rows against runtime.agents-in-flight 6, 50 reads keys, 21 slices, 6 mandatory roles, 5 writer outputs, 73 never entries (47 unenforced), 68 rule tags and 5 protocol file names against AGENTS.md, a tagged charter; roles by layer layer.roles=12, by acts-as cycle=1, item=11; role unit bytes repo.house.gov-spec-writer=339; 0 stand-in waiver(s), 0 stand-in declaration(s); R16 3471 handoff(s) and 267 return(s) graded, 1880 legacy row(s), 6 stale; R17 1 citation(s) over 3 route(s); R18 7 sub-head(s), 7 key(s), 1 declared; 1 defect(s)
```
