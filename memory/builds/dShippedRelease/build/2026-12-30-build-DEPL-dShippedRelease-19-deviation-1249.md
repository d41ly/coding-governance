# DEPL-dShippedRelease-19 deviation 1249 — files beside those the spec lists

**Serves:** deviation DEPL-dShippedRelease-19

- **Departs from:** `DEPL-dShippedRelease-19@rev-8` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Ten files are listed.
- **After:** Written as well: the kit's README, the subject pins, the self-test budgets, the feature dossier and the kickoff manifest's stamp. adapters.py gains the declared points as an argument of write_adapter_row.
- **Cause:** builder discovery
- **Reason:** A leg owes its pin, its budget and its dossier claim, and a changed leg manifest owes the stamp. The project's file holds adapter rows alone, so the check of a row reads its point from the registry.
- **Evidence:** `tools/integrations/adapters.py#write_adapter_row`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-19
- **Made-by:** lease-dShippedRelease
- **Origin:** written
