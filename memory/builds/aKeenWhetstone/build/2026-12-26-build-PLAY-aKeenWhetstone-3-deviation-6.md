# PLAY-aKeenWhetstone-3 deviation 6 — the arms file carries a ninth column, the tokens read back from the cache

**Serves:** deviation PLAY-aKeenWhetstone-3

- **Departs from:** PLAY-aKeenWhetstone-3@rev-1 [§4]
- **Hand-off:** spec-to-code
- **Before:** `11-arms.tsv` holds one row a start with eight columns: arm, agent run id, started, minutes, input tokens, output tokens, commits, ended by.
- **After:** the committed file holds those eight and `cache_read_tokens`. The comparison quotes the ninth column beside the others, says what each one counts, and gives neither to the score.
- **Cause:** builder discovery
- **Reason:** the harness reports tokens read from the cache apart from those read fresh or written to it, and one input figure would have hidden either the larger number or the difference.
- **Evidence:** the header line of the committed `11-arms.tsv`, and the clause of the unit's work order that names the column. (DERIVED from the builder's probe, node a, 2026-12-26)
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aKeenWhetstone under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** PLAY-aKeenWhetstone-3
- **Made-by:** lease-aKeenWhetstone
- **Origin:** written
