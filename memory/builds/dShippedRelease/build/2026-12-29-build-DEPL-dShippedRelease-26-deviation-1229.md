# DEPL-dShippedRelease-26 deviation 1229 — the emitter reads its key through the loop kit's reader

**Serves:** deviation DEPL-dShippedRelease-26

- **Departs from:** `DEPL-dShippedRelease-26@rev-8` [4 The policy reads]
- **Hand-off:** spec-to-code
- **Before:** `ci_emit.py` reads its key through the integrations kit's own adapter.
- **After:** It reads `platforms.supported` through the loop kit's `read_policy_value`, as `release.py` beside it does, and refuses where that kit or the policy kit is absent.
- **Cause:** builder discovery
- **Reason:** That adapter is DEPL-dShippedRelease-78's S42 and does not stand. The integrations kit requires the loop kit, and the runtime kit which requires the policy kit.
- **Evidence:** `tools/integrations/ci/ci_emit.py#read_supported_platforms`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-26
- **Made-by:** lease-dShippedRelease
- **Origin:** written
