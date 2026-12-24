# TOOL-dUncutBrief-1 — acceptance ledger

**Serves:** log TOOL-dUncutBrief-1
**Caused-by:** TOOL-dUncutBrief-1

One builder pass over `38e1fb7976`. No merge bar, no self-test suite and no slice of one ran in it; each
line below is a direct probe of the pass's working tree, and AC1 to AC3 were run at the base first, where
each printed red. Arm 56's Python program, cut from the suite and run alone over a scratch install of the
kit, printed 1 for its filled, absent and placeholder cases. Arm 56 itself has not run, and its red at the
base and green at the unit are owed to the main loop at the close.

**Evidences:** TOOL-dUncutBrief-1
- AC1 — `python tools/roles/render_agents.py --write` — it printed 12 agent types and 1 index unchanged, `git status --porcelain .claude/agents .claude/roles.json` then printed nothing, and the probe printed `ok []`; at the base it printed `red` with the vocabulary, the six roles and `record-kinds`.
- AC2 — `WANT=handed` — over this build's own brief the render probe printed `handed ok []`; at the base, `handed red` and the six roles.
- AC3 — `WANT=absent` — over the dWitnessedBar brief the same probe printed `absent ok []`; at the base, `absent red` and the six roles.
- AC4 — `grep -c 'check_arm "arm 56 ' tools/roles/adopt-roles.test.sh` — it printed 3, and `FLOOR_ASSERTIONS=` reads 295 where the parent commit holds 292.
- AC5 — `grep -c 'brief:limitations' help/roles.md` — it printed 2, and the sentences say what is handed and what an absent or unfilled section prints.
