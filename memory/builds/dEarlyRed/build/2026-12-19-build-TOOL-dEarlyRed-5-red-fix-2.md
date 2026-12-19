# TOOL-dEarlyRed-5 red-fix 2 — shell hygiene (a location probe asked from a moved directory) fixed in ee5db7b0

**Serves:** red-fix TOOL-dEarlyRed-5

- **Leg:** shell hygiene (a location probe asked from a moved directory)
- **Red line:** tools/run-gates/run-gates.test.sh: the location probe `-C "$AD/repo" --show-toplevel` is asked bare and no registry row declares it
- **Files:** tools/run-gates/run-gates.test.sh
- **Commit:** ee5db7b0615f436af2cf88f7a97a504bc278c9c7
- **Rerun:** OWED · VERIFYING · its last run was fail at 3f56e650
- **Caused-by:** TOOL-dEarlyRed-5
