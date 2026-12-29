# DEPL-dShippedRelease-89 deviation 1236 — an unmarked workflow with no table is the project's own, by an exit and a row of its own

**Serves:** deviation DEPL-dShippedRelease-89

- **Departs from:** `DEPL-dShippedRelease-89@rev-6` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** `render` with no table and a `gov-bar.yml` on disk calls it stale and exits 3, whoever wrote it.
- **After:** It does so where the first line is the emitter's marker. Any other file, a folder or a file behind a link exits 4 on `gov-bar.yml is the adopter's own`, which the row `ci-file-not-ours` accepts, and `apply`, `install` and `update` leave it.
- **Cause:** builder discovery
- **Reason:** The build brief asks that a file the kits did not write be named by no failure. DEPL-dShippedRelease-125 S25 and DEPL-dShippedRelease-138 S14 state this exit and this row, and an outcome probe reads no marker, so one exit cannot tell the two apart.
- **Evidence:** `tools/integrations/ci/ci_emit.py#read_undeclared`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-89
- **Made-by:** lease-dShippedRelease
- **Origin:** written
