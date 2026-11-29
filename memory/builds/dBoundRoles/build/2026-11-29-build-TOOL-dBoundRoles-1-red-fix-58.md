# TOOL-dBoundRoles-1 red-fix 58 — instruction render (one renderer of record) fixed in 926829da

**Serves:** red-fix TOOL-dBoundRoles-1

- **Leg:** instruction render (one renderer of record)
- **Red line:** render-playbook: red · legacy · .claude/agents/gov-diff-reviewer.md is stale: it is no instruction file · remedy: drop it from instructions-legacy.txt (and gov-spec-reviewer.md)
- **Files:** memory/project/instructions-legacy.txt
- **Commit:** 926829dad78a661d4ca00272564d5c817392893c
- **Rerun:** python tools/playbook/render_playbook.py --check-render: both stale-row reds gone; with the next commit's widen, 0 red in the table, the status arm and the legacy list
- **Caused-by:** TOOL-dBoundRoles-1
