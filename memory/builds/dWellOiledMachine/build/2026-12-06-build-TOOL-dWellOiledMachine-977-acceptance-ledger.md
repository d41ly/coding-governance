# TOOL-dWellOiledMachine-977 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-977
**Caused-by:** TOOL-dWellOiledMachine-977

No merge bar and no self-test suite ran in this pass, and no gate leg. The criteria were observed on 2026-12-13
(PINNED 2026-12-13) at base `6994ab12`, from the worktree root, by §6's own commands. The line is the one the
saved patch of unit 21's fix pass carries, which `git apply --check` accepted at `6994ab12`.

**Evidences:** TOOL-dWellOiledMachine-977
- AC1 — red first: before the edit, §6's probe raised `AttributeError: 'NoneType' object has no attribute
  '__dict__'` from `dataclasses`. After it, the probe printed
  `['instruction_units:extract_repo', 'instruction_units:extract_unit', 'tag_index:extract_citations']`.
- AC2 — `grep -n -A1 'sys.modules\[spec.name\] = mod' tools/playbook/tag_index.py` printed one match at line 247
  (PINNED 2026-12-13), and line 248 is `spec.loader.exec_module(mod)`.
- AC3 — before the commit, `git diff --cached --name-only -- tools/` printed `tools/playbook/tag_index.py` and no
  other path. The main loop reads `git show --name-only --format= <unit commit> -- tools/` on the commit itself.

Owed to the main loop at the close: the bar; the unit declares no `New arm:` line.
