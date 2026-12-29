# DEPL-dShippedRelease-19 deviation 1244 — the adapter row carries run, kit and anchor, and its own probe is filled by the runtime kit

**Serves:** deviation DEPL-dShippedRelease-19

- **Departs from:** `DEPL-dShippedRelease-19@rev-8` [2 S4, 4]
- **Hand-off:** spec-to-code
- **Before:** The row holds the header the spec prints, its probe spelled with the tool root's token and the kit's folder, and it names no run.
- **After:** The row carries run, kit and anchor as well, and run and probe name the program by the tool token. The scope probe nested in grant is the repository's own path, as written.
- **Cause:** builder discovery
- **Reason:** check_adapter_header refuses a row with no run since DEPL-dShippedRelease-15 landed, and the runtime kit fills the tool token from kit and anchor, so the row holds where a project moved the kit.
- **Evidence:** `tools/integrations/ci_import.py#render_import_row`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-19
- **Made-by:** lease-dShippedRelease
- **Origin:** written
