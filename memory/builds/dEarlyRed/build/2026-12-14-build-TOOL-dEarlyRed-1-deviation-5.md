# TOOL-dEarlyRed-1 deviation 5 — the module spells the record's word as its exit under --verdict-exit, since exit 0 alone cannot tell clean, unarmed and none apart

**Serves:** deviation TOOL-dEarlyRed-1

- **Departs from:** `TOOL-dEarlyRed-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the runner's step 8 takes the module's verdict and writes shell as clean, red, refused, unarmed or none, while the module exits 0 for clean, unarmed and no shell file touched alike and its output is not captured
- **After:** pass_shell.py takes an optional --verdict-exit that exits 0 clean, 1 red, 2 refused, 3 unarmed, 4 none; pass-legs.sh passes it and maps the code to the word, while the plain verb keeps the spec's 0, 1 and 2
- **Cause:** builder discovery
- **Reason:** the five words cannot be derived from three exit codes with the output uncaptured, and a capture would contradict the runner's no-capture rule; the flag keeps every acceptance criterion's exit as written
- **Evidence:** tools/run-gates/pass_shell.py#main
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-1
- **Made-by:** lease-dEarlyRed
