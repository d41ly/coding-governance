# DEPL-dShippedRelease-24 deviation 1207 — the kit's descriptor names the key it reads

**Serves:** deviation DEPL-dShippedRelease-24

- **Departs from:** `DEPL-dShippedRelease-24@rev-6` [4 Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists no descriptor.
- **After:** `install.guards` is a member of `policies` in `tools/govkit/entries/settings-merge.kit.toml`.
- **Cause:** builder discovery
- **Reason:** That list states which keys the kit reads, and the kit reads this one now.
- **Evidence:** `tools/settings-merge.py#derive_settings_target`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-24
- **Made-by:** lease-dShippedRelease
- **Origin:** written
