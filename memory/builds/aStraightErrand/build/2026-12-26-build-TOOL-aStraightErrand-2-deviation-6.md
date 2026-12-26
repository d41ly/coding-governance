# TOOL-aStraightErrand-2 deviation 6 — a kind that takes a name needs a third value filled in

**Serves:** deviation TOOL-aStraightErrand-2

- **Departs from:** TOOL-aStraightErrand-2@rev-2 [2. Scope]
- **Hand-off:** spec-to-code
- **Before:** S2: for every kind the generic door writes, the printed line passes once the slug and the unit id are filled in
- **After:** For log, research and design-record, whose rows have an empty id-rule, the line also holds --name with a <stem> to fill in, and the help says so and names the home the path must match
- **Cause:** builder discovery
- **Reason:** Section 4 has the help ask for --name <stem> on those rows, and no source holds a stem the home and the file-name rules both take, so S2 cannot hold for them as written
- **Evidence:** tools/memory-tree/gov_record.py render_kind_help; the three lines, all filled in, each wrote in a scratch clone
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aStraightErrand under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aStraightErrand-2
- **Made-by:** lease-aStraightErrand
- **Origin:** written
