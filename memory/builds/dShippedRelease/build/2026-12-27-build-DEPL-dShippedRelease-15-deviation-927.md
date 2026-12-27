# DEPL-dShippedRelease-15 deviation 927 — the factory asks for a purpose, and the version sits in a module of the kit

**Serves:** deviation DEPL-dShippedRelease-15

- **Departs from:** `DEPL-dShippedRelease-15@rev-8` [2, S1]
- **Hand-off:** spec-to-code
- **Before:** The kit is made by core.py new tool-kit with the name and the layer, and holds four files beside its descriptor.
- **After:** The command took --purpose too, which the factory requires. The module it wrote for the version constant alone is folded into adapters.py, which the descriptor's version_from names.
- **Cause:** builder discovery
- **Reason:** A module that holds one constant is a file nobody reads.
- **Evidence:** `tools/integrations/adapters.py#KIT_INTEGRATIONS_VERSION`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-15
- **Made-by:** lease-dShippedRelease
- **Origin:** written
