# TOOL-dBoundRoles-20 red-fix 58 — lexicon naming predicates fixed in 68902cb1

**Serves:** red-fix TOOL-dBoundRoles-20

- **Leg:** lexicon naming predicates
- **Red line:** verb offenders 1447 over pin 1443: compose_roles and compose_workflows in tools/roles/roles_lib.py lead with the undeclared verb compose
- **Files:** memory/map/generated/symbols.json, tools/loop/loop_lib.py, tools/roles/README.md, tools/roles/check_roles.py, tools/roles/handoff.py, tools/roles/render_agents.py, tools/roles/roles_lib.py
- **Commit:** 68902cb1866a76c3a09db4e5a71a9b778ff4cc7c
- **Rerun:** python tools/lexicon/lexicon.py --offenders · both keys absent, verb offenders 1445 (the other two over the pin are inline refuse_wrong_shell copies, which the pin move answers)
- **Caused-by:** TOOL-dBoundRoles-20
