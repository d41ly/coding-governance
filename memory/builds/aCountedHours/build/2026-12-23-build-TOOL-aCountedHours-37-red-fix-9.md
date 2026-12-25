# TOOL-aCountedHours-37 red-fix 9 — shell hygiene (a location probe asked from a moved directory) fixed in 4550f2a8

**Serves:** red-fix TOOL-aCountedHours-37

- **Leg:** shell hygiene (a location probe asked from a moved directory)
- **Red line:** tools/run-gates/pass-legs.sh: the location probe is asked bare and no registry row declares it
- **Files:** tools/run-gates/pass-legs.sh, tools/workflows/instructions.toml, tools/workflows/unattended-unit.js
- **Commit:** 4550f2a85280c63d685d09ab2b43e8ae9bbae2b1
- **Rerun:** OWED · VERIFYING · its last run was fail at 5daeac01
- **Caused-by:** TOOL-aCountedHours-37
