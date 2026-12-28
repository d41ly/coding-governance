# TOOL-dIndexedDesign-15 deviation 594 — the files the new harness and module also need

**Serves:** deviation TOOL-dIndexedDesign-15

- **Departs from:** `TOOL-dIndexedDesign-15@rev-5` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the workflows, playbook, roles, loop, policy and memory-tree files, and no file that registers a harness or a delegate
- **After:** the pass also writes .gitattributes, tools/gate-legs.json, tools/govkit/registry.toml, tools/govkit/selftest.py, tools/runtime/points.toml, tools/runtime/shape.py, tools/workflows/unattended-build.test.sh, tools/memory-tree/check-verdict-epoch.sh, tools/memory-tree/kit.toml, the kickoff manifest's stamp and three help pages
- **Cause:** builder discovery
- **Reason:** a declared harness with no role-harnesses row reds shape.py --check-rows, the renderer refuses a layout missing a template, the verdict-epoch closure refuses an import it does not list, and the leg that runs the harness cases has to trip on the harness
- **Evidence:** tools/runtime/shape.py#check_role_harness_rows
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-15
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
