# TOOL-dBoundRoles-1 red-fix 59 — instruction render (one renderer of record) fixed in 7e0d393c

**Serves:** red-fix TOOL-dBoundRoles-1

- **Leg:** instruction render (one renderer of record)
- **Red line:** render-playbook: red · legacy · .claude/agents/gov-architect.md is neither rendered from units nor on instructions-legacy.txt · remedy: render it from units (and gov-planner.md, gov-prompt-writer.md, gov-reviewer.md)
- **Files:** memory/builds/dBoundRoles/README.md, memory/builds/dBoundRoles/build/2026-11-29-build-TOOL-dBoundRoles-1-widen-24.md, memory/builds/dBoundRoles/spec/2026-10-25-spec-TOOL-dBoundRoles-1.md, memory/project/instructions-legacy.txt
- **Commit:** 7e0d393c4a6a7cb72e91ff34b3c37653460640ce
- **Rerun:** python tools/playbook/render_playbook.py --check-render at 7e0d393c4: exit 0, 0 red in the table, the status arm and the legacy list
- **Caused-by:** TOOL-dBoundRoles-1
