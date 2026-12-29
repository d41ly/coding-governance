# DEPL-dShippedRelease-89 deviation 1238 — the lost render is a second loss of a case that stood

**Serves:** deviation DEPL-dShippedRelease-89

- **Departs from:** `DEPL-dShippedRelease-89@rev-6` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** The case `apply-render-lost` stubs `render` to exit 0 and write nothing, and no row is declared for that code.
- **After:** The case held the emitter's own refusal, by DEPL-dShippedRelease-74, and keeps it. An emptied emitter is its second loss. A row of exit 0 is declared, it does not match with no file there, and `apply` fails by its look at the absent file.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-88 kept the row, since nothing else refuses that loss on `update`.
- **Evidence:** `tools/integrations/ci/ci_emit.py#run_apply_plants`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-89
- **Made-by:** lease-dShippedRelease
- **Origin:** written
