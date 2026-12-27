# DEPL-dShippedRelease-6 deviation 952 — a deploy engine's probe is handed the environment

**Serves:** deviation DEPL-dShippedRelease-6

- **Departs from:** `DEPL-dShippedRelease-6@rev-6` [2, S6]
- **Hand-off:** spec-to-code
- **Before:** The row's probe is read-current, and check_adapter_probe of DEPL-dShippedRelease-15 runs a probe with no word after it.
- **After:** check_adapter_probe takes the words that follow the probe, and the pick hands the environment to a deploy engine's. The kit's README and the header's text say so. A verify's probe takes none, as before.
- **Cause:** builder discovery
- **Reason:** read-current takes an environment, so the probe as the row states it could only refuse. A probe that read every environment would stop a release into one because another does not answer.
- **Evidence:** `tools/integrations/adapters.py#check_adapter_probe`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-6
- **Made-by:** lease-dShippedRelease
- **Origin:** written
