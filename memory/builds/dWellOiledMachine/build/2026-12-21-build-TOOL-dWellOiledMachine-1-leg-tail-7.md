# TOOL-dWellOiledMachine-1 leg-tail 7 — instruction render (one renderer of record) failed in run unattended-179788218809434812073-633

**Serves:** leg-tail TOOL-dWellOiledMachine-1

- **Leg:** instruction render (one renderer of record)
- **Hash:** d73d4bb96fa7014a4e575f26f9a63078c7a5c564
- **Run:** unattended-179788218809434812073-633
- **Sha:** 21039b2d18e5bff92f57d0f17a1b0b520c481415
- **Cause:** run:dWellOiledMachine

```
# run-gates | leg instruction render (one renderer of record) | exit 1
  unplaced   repo.house.gov-spec-writer · level 5 · no unit slot of this render selects it
  budget    load-set — BUDGET WARN · AGENTS.md · 24312 bytes over AGENTS.md 23375 · budgets.enforce is warn · key budgets."AGENTS.md" · largest: gov:playbook 23178 · repository 1134
gate-warn	size	AGENTS.md	AGENTS.md · 24312 bytes over 23375
  budget    load-set — AGENTS.md · 24312 bytes of 32768 (CODEX_MAX)
render-playbook OK — region matches a fresh render, no placeholder survived
agent-instructions OK — AGENTS.md + aliases [claude] correctly wired.
playbook-parity: S4 graded 899 file(s); 1512 line(s) carry a section sign, any charter citation among them failed above
playbook-parity OK — 21 kit(s) documented or waived · pairs in agreement
render-playbook: messages · DRIFT tools/runtime/messages.json: it differs from a render of the message templates and their units; run --render-scope messages
render-playbook: messages · 10 file(s) checked · 1 drifted
render-playbook: gate · 0 red in the table, the status arm and the legacy list
```
