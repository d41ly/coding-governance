# TOOL-dSteadyHold-3 deviation 11 — the README holds no front-matter table, so the retirement is said in the generator's row

**Serves:** deviation TOOL-dSteadyHold-3

- **Departs from:** `TOOL-dSteadyHold-3@rev-1` [5. Production-readiness checklist]
- **Hand-off:** spec-to-code
- **Before:** user docs: the memory-tree README's front-matter table names when the status: key retires
- **After:** the README has no front-matter table, so one sentence in its gen_build_index.py row names when the status key retires and what --check and --write do then
- **Cause:** builder discovery
- **Reason:** no table in tools/memory-tree/README.md lists the front-matter keys; the one declaration of them is FRONT_MATTER_KEYS in the generator, and the row describing gen_build_index.py is where the README speaks of a build's status
- **Evidence:** tools/memory-tree/gen_build_index.py#FRONT_MATTER_KEYS
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-3
- **Made-by:** lease-dSteadyHold
- **Origin:** written
