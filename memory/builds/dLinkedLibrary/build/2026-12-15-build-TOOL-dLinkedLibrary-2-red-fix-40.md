# TOOL-dLinkedLibrary-2 red-fix 40 — roles render wiring fixed in 1dcad425

**Serves:** red-fix TOOL-dLinkedLibrary-2

- **Leg:** roles render wiring
- **Red line:** render_agents: drift .claude/roles.json — roles: remedy bash tools/roles/adopt-roles.sh --scaffold
- **Files:** .claude/roles.json
- **Commit:** 1dcad425d4bdc6a8d1270e8e2861a93b4f22fd74
- **Rerun:** the leg's own command, `adopt-roles.sh --check`, exits 0 with `12 agent type(s) and 1 index graded`; the only delta is gov-reuse-scout's role-sha, 08cd7139f0ac to 377096456178 (PINNED, at 1dcad425)
- **Caused-by:** TOOL-dLinkedLibrary-2
