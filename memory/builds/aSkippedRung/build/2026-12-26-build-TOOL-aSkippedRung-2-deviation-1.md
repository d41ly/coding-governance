# TOOL-aSkippedRung-2 deviation 1 — the held test formats the rule between its quotes, so a table entry with no rule name still reads UNWIRED

**Serves:** deviation TOOL-aSkippedRung-2

- **Departs from:** TOOL-aSkippedRung-2@rev-1 [§4]
- **Hand-off:** spec-to-code
- **Before:** the third list tests `q + x + q in src`, x each rule declared for the directory of the source.
- **After:** it tests `f"{q}{x}{q}" in src`. For every rule that is a string the two are the same test.
- **Cause:** builder discovery
- **Reason:** a refusal entry of the pack table that names no rule gives x the value None. The concatenation then raises, the grade exits 1, and every line it had collected is lost. The base check prints one UNWIRED line naming the pack, and S2 says nothing else about the join moves.
- **Evidence:** a scratch repository whose table holds one entry with no `rule` key, over a composing stub: the concatenation prints `the pack grade exited 1`, and the format prints `declares refusal rule None`. (DERIVED from the builder probe, node a, 2026-12-26)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aSkippedRung under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSkippedRung-2
- **Made-by:** owner
- **Origin:** written
