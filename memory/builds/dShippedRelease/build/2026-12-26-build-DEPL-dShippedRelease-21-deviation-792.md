# DEPL-dShippedRelease-21 deviation 792 — the kit schema stops requiring a layer of every descriptor

**Serves:** deviation DEPL-dShippedRelease-21

- **Departs from:** `DEPL-dShippedRelease-21@rev-5` [S1]
- **Hand-off:** spec-to-code
- **Before:** S1 adds four fields to `kit-schema.toml` and leaves the `layer` field, which that file requires of every descriptor, as it stands
- **After:** the `layer` field reads `optional`, and `check_layers.py` alone holds which descriptor owes one
- **Cause:** builder discovery
- **Reason:** S2 gives lib's descriptor no `layer`, and the conformance gate reds an absent required key, so S1 and AC1 could not both hold; a kit outside a shared directory with no layer is still red under the layer check
- **Evidence:** `tools/playbook/kit-schema.toml#layer`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-21
- **Made-by:** lease-dShippedRelease
- **Origin:** written
