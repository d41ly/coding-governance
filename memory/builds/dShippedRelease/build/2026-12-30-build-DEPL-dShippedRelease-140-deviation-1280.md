# DEPL-dShippedRelease-140 deviation 1280 — the arm of the adopter's own run stands in the matrix, over the files an install lands

**Serves:** deviation DEPL-dShippedRelease-140

- **Departs from:** `DEPL-dShippedRelease-140@rev-6` [6 AC4, 7]
- **Hand-off:** spec-to-code
- **Before:** The second new arm is in `tools/integrations/ci/ci_emit.py`, and AC4 installs by `apply --kits integrations`.
- **After:** `mint-not-shipped` in `MINT_CASES` is that arm. It writes into a scratch project the files that the kit and all it requires land, as `resolve_entry` answers them, runs the installed `--fixture` there, and holds exit 0, no word of `mint-` and a case that says it was not driven. The `apply` of AC4 was run by hand with every required kit named, since it refuses `integrations` alone.
- **Cause:** builder discovery
- **Reason:** An arm in the emitter would have to spell the word that AC3 asks to be absent from that file, and would need the deployer to install itself. An `apply` of the whole closure would run each adopter, which no case of the fixture reads.
- **Evidence:** tools/govkit/matrix.py#check_adopter_fixture
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-140
- **Made-by:** lease-dShippedRelease
- **Origin:** written
