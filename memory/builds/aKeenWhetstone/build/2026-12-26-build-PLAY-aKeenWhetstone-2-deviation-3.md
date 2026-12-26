# PLAY-aKeenWhetstone-2 deviation 3 — a perturbed tree on which the old command dies with a traceback is not used

**Serves:** deviation PLAY-aKeenWhetstone-2

- **Departs from:** PLAY-aKeenWhetstone-2@rev-1 [§4]
- **Hand-off:** spec-to-code
- **Before:** the perturbation search stops at three trees of which two changed the old command's output, or at twelve tries, and any changed output counts.
- **After:** a tree on which the old command prints a traceback counts as a try and is not used for the comparison; its count is printed as unfit.
- **Cause:** builder discovery
- **Reason:** a Python traceback prints line numbers and source text, and the declared normaliser holds neither, so any commit that moves a line above the failing one would read as behaviour-changed with its behaviour unchanged.
- **Evidence:** the judge's fixture command dies with a traceback on the tree whose data file is deleted, and a commit that removes a definition above it moves the printed line numbers. (DERIVED from the builder's probe, node a, 2026-12-26)
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aKeenWhetstone under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** PLAY-aKeenWhetstone-2
- **Made-by:** lease-aKeenWhetstone
- **Origin:** written
