# DEPL-dShippedRelease-56 deviation 887 — the running and the killed core are read in the worlds of two landed cases

**Serves:** deviation DEPL-dShippedRelease-56

- **Departs from:** `DEPL-dShippedRelease-56@rev-4` [6, AC1 to AC3]
- **Hand-off:** spec-to-code
- **Before:** `engine-core-running` and `engine-core-killed` are cases of their own, and AC2's walk re-runs with no end named.
- **After:** Both are names in `CASE_NAMES`: `--case engine-core-running` runs `engine-close` and `--case engine-core-killed` runs `engine-landed`, each check named by its criterion. AC2's second walk is `run_deploy_items` itself over the driver's own verbs, ended before `item.deploy.distill`.
- **Cause:** builder discovery
- **Reason:** Each world was already built by a case of DEPL-dShippedRelease-4, and every full bar pays for one more. What AC2 asks is settled by the core and the record items, and that world has no kickoff engine for the items after them.
- **Evidence:** `tools/loop/deploy_fixture.py#check_engine_close` and `tools/loop/deploy_fixture.py#check_engine_landed`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-56
- **Made-by:** lease-dShippedRelease
- **Origin:** written
