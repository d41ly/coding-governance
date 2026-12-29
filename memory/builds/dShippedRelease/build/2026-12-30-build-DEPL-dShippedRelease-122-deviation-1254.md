# DEPL-dShippedRelease-122 deviation 1254 — the exit is read in the context its argv was resolved by, and no answer of a target is read

**Serves:** deviation DEPL-dShippedRelease-122

- **Departs from:** `DEPL-dShippedRelease-122@rev-9` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** The context is `target_context` over the root's `.governance/deploy.toml`, read once.
- **After:** The context is `derive_home_ctx`, built for each raised entry ahead of its regenerate loop. `cmd_mint` calls neither `load_deploy` nor `target_context`. This serves S2 of DEPL-dShippedRelease-126 and S2 of DEPL-dShippedRelease-145, which find it built.
- **Cause:** builder discovery
- **Reason:** Both later units replace the first shape, and nothing between them and this one reads it. In the first shape a probe would name another kit folder than the argv it judges, and an answer of gov's own file could end every landing.
- **Evidence:** tools/govkit/govkit.py#cmd_mint
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-122
- **Made-by:** lease-dShippedRelease
- **Origin:** written
