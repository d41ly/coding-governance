# TOOL-aLoweredFloor-12 red-fix 6 — shell hygiene (a loop fed by a command substitution) fixed in 19a8ea1c

**Serves:** red-fix TOOL-aLoweredFloor-12

- **Leg:** shell hygiene (a loop fed by a command substitution)
- **Red line:** tools/run-gates/run-gates.test.sh: the registry declares 1 site(s) at `<<<` and the scan measures 3 — the count may fall with the sites and may not rise
- **Files:** tools/run-gates/run-gates.test.sh
- **Commit:** 19a8ea1cedd6b03d46737148f5dbc6cd65fcadb0
- **Rerun:** python3 tools/gate-lint/sh_hygiene.py memory/project/substitution-fed-loops.txt · OK — 57 declared site(s) in 43 row(s), no undeclared loop fed by a command substitution
- **Caused-by:** TOOL-aLoweredFloor-12
