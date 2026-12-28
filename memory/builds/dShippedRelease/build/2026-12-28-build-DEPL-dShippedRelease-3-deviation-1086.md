# DEPL-dShippedRelease-3 deviation 1086 — the cadence row finds its program by kit and anchor, not by a folder under the prefix

**Serves:** deviation DEPL-dShippedRelease-3

- **Departs from:** `DEPL-dShippedRelease-3@rev-5` [2 Scope S8]
- **Hand-off:** spec-to-code
- **Before:** run is {python}, {prefix}/runtime/kits_cut.py, tick.
- **After:** run is {python}, {tool}, tick, with kit runtime and anchor kits_cut.py, as the shipped row release has them.
- **Cause:** builder discovery
- **Reason:** An install may home the runtime kit in a folder of another name, where the spelled path starts nothing.
- **Evidence:** `tools/runtime/supervise.py#render_adapter_argv`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-3
- **Made-by:** lease-dShippedRelease
- **Origin:** written
