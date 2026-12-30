# DEPL-dShippedRelease-22 deviation 1266 — a leg of its own, and files beside those the spec lists

**Serves:** deviation DEPL-dShippedRelease-22

- **Departs from:** `DEPL-dShippedRelease-22@rev-9` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Thirteen files are listed and the cases have no leg.
- **After:** The leg tracker mirror selftest runs the cases, held as the kit's others are. Written as well: the leg manifest, both kits' READMEs, the subject pins, the self-test budgets, the feature dossier and the kickoff manifest's stamp.
- **Cause:** builder discovery
- **Reason:** Cases no leg runs are never seen red. DEPL-dShippedRelease-78 S12 would add a leg of that name. The declared write set of this pass names the manifest and one README; no open unit holds the others.
- **Evidence:** `tools/integrations/kit.toml#tracker-mirror-selftest`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-22
- **Made-by:** lease-dShippedRelease
- **Origin:** written
