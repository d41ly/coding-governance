# DEPL-dShippedRelease-22 deviation 1259 — the rows name their kit and not its path

**Serves:** deviation DEPL-dShippedRelease-22

- **Departs from:** `DEPL-dShippedRelease-22@rev-9` [4 The adapter row, S4 and S6]
- **Hand-off:** spec-to-code
- **Before:** The cadence row runs {prefix}/integrations/tracker_mirror.py.
- **After:** Both rows name kit integrations and anchor tracker_mirror.py, and their argv is {python} {tool} and a verb.
- **Cause:** builder discovery
- **Reason:** render_adapter_argv fills {tool} from the installed place of the kit. A row whose kit is absent then prints `not installed` and runs nothing, and a kit an adopter homed elsewhere still resolves.
- **Evidence:** `tools/runtime/supervise.py#render_adapter_argv`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-22
- **Made-by:** lease-dShippedRelease
- **Origin:** written
