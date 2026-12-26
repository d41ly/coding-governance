# TOOL-dIndexedDesign-14 deviation 577 — a case hands the index as a command, not as its text

**Serves:** deviation TOOL-dIndexedDesign-14

- **Departs from:** `TOOL-dIndexedDesign-14@rev-7` [§2 S2]
- **Hand-off:** spec-to-code
- **Before:** `input` holds `index`, the `name — description` of every class at `before`
- **After:** `input.index` is the command that prints those lines, the corpus instrument's `index <before>` verb, and each case gains a `classes` key, the names of that index, which the scorer reads and no scout is handed
- **Cause:** builder discovery
- **Reason:** The harness takes its cases as an argument a session writes out, and the text of every case's index runs to megabytes, so AC6 could never have run; a command keeps the withheld keys withheld and the file small
- **Evidence:** tools/workflows/experiment.js#parseLine
- **Risk:** breaking
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-14
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
