# DEPL-dShippedRelease-120 deviation 1253 — the case installs once with the emitter there before it takes it away

**Serves:** deviation DEPL-dShippedRelease-120

- **Departs from:** `DEPL-dShippedRelease-120@rev-6` [6 AC2]
- **Hand-off:** spec-to-code
- **Before:** The case `stop-kit-file-absent` stubs the adopter to exit 3 with the emitter gone, and reads one failed `apply`.
- **After:** It drives `apply` twice by one stub. Where the stub stays in the project the stop is accepted, and where it removes itself first `apply` fails, reads `unclassified` and names the workflow as absent.
- **Cause:** builder discovery
- **Reason:** An exit that no row names fails as well. With the accepted install beside it, the emitter's absence is the one difference, so the case cannot hold over a row whose code has moved.
- **Evidence:** `tools/integrations/ci/ci_emit.py#check_absent_emitter`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-120
- **Made-by:** lease-dShippedRelease
- **Origin:** written
