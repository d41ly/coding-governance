# DEPL-dShippedRelease-140 deviation 1276 — a run with no argument leaves out the one case that takes minutes, and names it

**Serves:** deviation DEPL-dShippedRelease-140

- **Departs from:** `DEPL-dShippedRelease-140@rev-6` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** With no argument `main` runs every entry of `MINT_CASES` after `check_outcome_probes`.
- **After:** It runs every entry but those of `MINT_HELD`, which holds `mint-regenerate-kits` alone. That one is named on a line of its own with the command that runs it, and again on the last line as `NOT RUN`. By `--case` it runs as before.
- **Cause:** builder discovery
- **Reason:** The brief of this pass asks that a case which takes minutes be one the leg does not run by default. A kit whose own regenerate stops a landing is then not seen by the leg. The route, its context and the tokens still are, by `mint-moved-kit`, `mint-no-outcome-kit` and `mint-descriptors`.
- **Evidence:** tools/govkit/matrix.py#MINT_HELD
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-140
- **Made-by:** lease-dShippedRelease
- **Origin:** written
