# TOOL-dGradedGrowth-10 deviation 9 — four more shapes the walk cannot read with certainty are refused

**Serves:** deviation TOOL-dGradedGrowth-10

- **Departs from:** `TOOL-dGradedGrowth-10@rev-1` [§4 What it refuses]
- **Hand-off:** spec-to-code
- **Before:** the table names twelve shapes
- **After:** four more are refused: a heredoc tag written in an ANSI-C quote or with a backslash inside its quotes, a line continuation that joins two characters that are not blanks, a double dollar glued to an opening bracket, and an ANSI-C quote in an expansion whose operator takes no pattern
- **Cause:** builder discovery
- **Reason:** A comparison of random short sources with bash 5.3 found each of them hiding a call that bash ran, with the source read as closed. The spec answers a new shape with another refusal. No tracked source holds one (DERIVED: the pass probe).
- **Evidence:** `tools/gate-lint/sh_hygiene.py#derive_literal_map`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-10
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
