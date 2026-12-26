# DEPL-dShippedRelease-21 deviation 791 — a shared home's descriptor carries no layer

**Serves:** deviation DEPL-dShippedRelease-21

- **Departs from:** `PLAY-dOrderedCharter-16@rev-4` [S2]
- **Hand-off:** spec-to-code
- **Before:** every descriptor carries a `layer`
- **After:** a descriptor whose home is a `shared` entry of `tools/playbook/layers.toml` carries none, is red where it carries one, and is no end of any edge
- **Cause:** builder discovery
- **Reason:** the register says a shared directory holds inline-copied primitives and no layer, so a layer on its descriptor would name one the register says it does not hold; dOrderedCharter is terminal, so this unit records the departure in its place
- **Evidence:** `tools/playbook/check_layers.py#check_layers`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** ask DEPL-dShippedRelease-42
- **Caused-by:** DEPL-dShippedRelease-21
- **Made-by:** lease-dShippedRelease
- **Origin:** written
