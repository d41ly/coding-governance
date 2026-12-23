# TOOL-dMendedMail-7 deviation 1 — the class grep prints eight lines beyond the guard sites, not six

**Serves:** deviation TOOL-dMendedMail-7

- **Departs from:** `TOOL-dMendedMail-7@rev-1` [4. Design, The class]
- **Hand-off:** spec-to-code
- **Before:** the class grep prints six lines beyond the five guard sites, three of them reads that write nothing
- **After:** it prints eight, five of them reads: the two further lines are `git log` reads whose `r["commit"]` subscript the pattern matches
- **Cause:** builder discovery
- **Reason:** the spec miscounts what its own predicate prints. Neither further line writes a commit or a merge, so the class and the five sites stand and no code differs from the design.
- **Evidence:** `tools/loop/loop_transition.py@9cada22b:714` and `tools/loop/position.py@b4f9499e:1018`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedMail under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedMail-7
- **Made-by:** owner
- **Origin:** written
