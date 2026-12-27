# DEPL-dShippedRelease-4 deviation 886 — nine named cases run in four worlds

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [6, and 7]
- **Hand-off:** spec-to-code
- **Before:** Section 6 names one fixture case per criterion.
- **After:** `engine-walk`, `engine-records`, `engine-landed` and `engine-close` hold every check, each named by its criterion, and `--case` takes the other names through `CASE_NAMES`.
- **Cause:** builder discovery
- **Reason:** Building the remote and its clones and landing on them is most of a case's time, and the leg that runs them is on every full bar.
- **Evidence:** `tools/loop/deploy_fixture.py#CASE_NAMES`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
