# DEPL-dShippedRelease-21 deviation 795 — what the purpose review reads for a kit

**Serves:** deviation DEPL-dShippedRelease-21

- **Departs from:** `DEPL-dShippedRelease-21@rev-5` [S4]
- **Hand-off:** spec-to-code
- **Before:** the kit population is tried on the H1 of the README beside the descriptor and then on the `--from` row its `id` names, and the review's printed lines are the record's body
- **After:** a README's text is what follows its dash, an H1 with no dash saying nothing, and the record holds the `--from` table above the printed lines, one row per kit no README speaks for, each naming the file its words are taken from
- **Cause:** builder discovery
- **Reason:** some READMEs open with the kit name alone, a flat entry and the two new directories have no README, and no tracked table names them with a purpose in its last cell, which is the cell the landed verb reads
- **Evidence:** `tools/memory-tree/record_kinds.py#scan_purpose_nodes`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-21
- **Made-by:** lease-dShippedRelease
- **Origin:** written
