# DEPL-dShippedRelease-87 deviation 1231 — the outcome row moves to the reserved code in this pass

**Serves:** deviation DEPL-dShippedRelease-87

- **Departs from:** `DEPL-dShippedRelease-87@rev-6` [3 Non-goals]
- **Hand-off:** spec-to-code
- **Before:** The `[[outcome]]` row is DEPL-dShippedRelease-88's, and the one file touched is `ci_emit.py`.
- **After:** The row `ci-not-declared` of `tools/integrations/kit.toml` states `code = 3` here, and its probe names the emitter alone. The row `ci-rendered`, which that unit takes out, stands.
- **Cause:** builder discovery
- **Reason:** With the code moved and the row left, `apply`, `install` and `update` each end at exit 1 over a project that asked for nothing. With the absent workflow in the probe, as DEPL-dShippedRelease-88 states it, the first and the last do so over a project that holds a file of that name of its own, which they accept today.
- **Evidence:** `tools/govkit/govkit.py#outcome_accepted`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-87
- **Made-by:** lease-dShippedRelease
- **Origin:** written
