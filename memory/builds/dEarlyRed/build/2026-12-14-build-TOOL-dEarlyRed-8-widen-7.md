# TOOL-dEarlyRed-8 widen 7 — shell-role widened

**Serves:** widen TOOL-dEarlyRed-8

- **Population:** shell-role
- **Keys:** `tools/run-gates/run-gates.sh`
- **Reason:** TOOL-dEarlyRed-8's cached fail arm grows run-gates.sh from 3996 to 4005 code lines (DERIVED by sh_hygiene.py --measure): the entry's rc parsed, the two header-dropping tail lines and rule 5's two empty-body guards before the comparison, the growth the spec's S6 names
- **Caused-by:** TOOL-dEarlyRed-8
