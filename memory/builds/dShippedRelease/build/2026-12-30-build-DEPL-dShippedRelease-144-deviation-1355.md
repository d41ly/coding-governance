# DEPL-dShippedRelease-144 deviation 1355 — a proof of the token walk that main reaches through its table of cases

**Serves:** deviation DEPL-dShippedRelease-144

- **Departs from:** `DEPL-dShippedRelease-144@rev-6` [2 S11 and 6 AC6]
- **Hand-off:** spec-to-code
- **Before:** `main` calls `check_regenerate_tokens` itself, beside `check_outcome_probes`, and an `ast` walk of `main` finds the call.
- **After:** `main` runs every entry of `MINT_CASES`, whose case `mint-descriptors` calls the walk under its liveness row, as DEPL-dShippedRelease-128 built it. The `ast` walk finds the call in `check_mint_descriptors`, that function in `MINT_CASES`, and that table in `main`. The new leg names the case, so an entry taken out of the table is a refused argument there.
- **Cause:** builder discovery
- **Reason:** A second call in `main` would grade the same rows twice in one run. What the criterion is red for, a walk that no run reaches, is held by the leg.
- **Evidence:** `tools/govkit/matrix.py#MINT_CASES`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-144
- **Made-by:** lease-dShippedRelease
- **Origin:** written
