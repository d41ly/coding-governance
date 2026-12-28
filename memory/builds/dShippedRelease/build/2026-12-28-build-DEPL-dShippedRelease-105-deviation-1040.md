# DEPL-dShippedRelease-105 deviation 1040 — a halt after exit 5 needed no code, and roll-forward halts nothing

**Serves:** deviation DEPL-dShippedRelease-105

- **Departs from:** `DEPL-dShippedRelease-105@rev-5` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** release.route with no verified SHA ends halted, and a halted ending from exit 5 raises release-halted under every deploy.on-verify-fail.
- **After:** It ends halted under rollback-and-ask and halt-and-alert, each with its item, as DEPL-dShippedRelease-15 S10 built it. Under roll-forward it ends rolled-forward with the ask alone, verified commit or not, and help/release.md says that the environment may stay down until a later landing.
- **Cause:** builder discovery
- **Reason:** Every halted ending raises the item already. AC2 asks for the outcome the setting names, and the risk line of section 5 keeps roll-forward the owner's choice.
- **Evidence:** `tools/integrations/release.py#run_release_route`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-105
- **Made-by:** lease-dShippedRelease
- **Origin:** written
