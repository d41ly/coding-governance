# DEPL-dShippedRelease-140 deviation 1279 — the emitter still loads the deployer for its apply cases, and none of that is a fact of gov alone

**Serves:** deviation DEPL-dShippedRelease-140

- **Departs from:** `DEPL-dShippedRelease-140@rev-6` [2 S4, 3]
- **Hand-off:** spec-to-code
- **Before:** `tools/integrations/ci/ci_emit.py` holds no `mint-` case, no govkit import and no spawn of the lander.
- **After:** It holds no `mint-` case, no import by name and no spawn of the lander. `load_deployer` stays: it loads the engine of the deployer from the tree where there is one, for the cases `apply-*` and `stop-kit-file-absent`. In a project that has none each of the six prints `NOT DRIVEN` and exits 0.
- **Cause:** builder discovery
- **Reason:** Those cases of DEPL-dShippedRelease-74 and the units after it read how an install of this kit ends in a project, which is a fact of the kit. They read no registry, descriptor or answer of gov: the source and the project are both made in a scratch folder.
- **Evidence:** tools/integrations/ci/ci_emit.py#load_deployer
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-140
- **Made-by:** lease-dShippedRelease
- **Origin:** written
