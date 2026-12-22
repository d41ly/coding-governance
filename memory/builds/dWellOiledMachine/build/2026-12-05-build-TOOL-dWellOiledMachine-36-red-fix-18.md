# TOOL-dWellOiledMachine-36 red-fix 18 — shell hygiene (a loop fed by a command substitution) fixed in 991c118a

**Serves:** red-fix TOOL-dWellOiledMachine-36

- **Leg:** shell hygiene (a loop fed by a command substitution)
- **Red line:** tools/unattended/unattended.sh: a loop is fed by `PFRT` holding a command substitution, and no registry row declares it (1 site(s))
- **Files:** tools/unattended/unattended.sh
- **Commit:** 991c118abc10f5de6ac8ad62bc6b0be1184b0a5f
- **Rerun:** python tools/gate-lint/sh_hygiene.py memory/project/substitution-fed-loops.txt → OK, exit 0
- **Caused-by:** TOOL-dWellOiledMachine-36
