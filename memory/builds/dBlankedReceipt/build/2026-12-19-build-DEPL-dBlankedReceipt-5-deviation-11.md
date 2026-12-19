# DEPL-dBlankedReceipt-5 deviation 11 — the section 6 harness's filter also prints the build-index render-owed note, which names every staged spec at the base and the unit alike

**Serves:** deviation DEPL-dBlankedReceipt-5

- **Departs from:** `DEPL-dBlankedReceipt-5@rev-1` [§6 AC1 AC4 AC5]
- **Hand-off:** spec-to-code
- **Before:** AC1, AC4 and AC5 say fx over the unit kit prints no line naming tFixture-64.md, tFixture-69.md or tFixture-66.md
- **After:** each prints the build-index line 'render owed under --staged — <spec> is staged as A' at both kits and no check 12 line for that spec; the suite arm asserts the check 12 line '<spec> (§10 Reuse audit' absent, and asserts the render-owed line present as the fixture's liveness
- **Cause:** builder discovery
- **Reason:** the harness's grep -F tFixture-6 matches the engine's build-index note for any staged added spec, a line no change to check 12 can move, so the literal criterion is red at both kits; the goal, D8 and D9, is the check 12 verdict, which the fixture probe observed: merge silent at the unit and named with the reuse_lookup-citation message at 16191ff7, held 65 named at both, indel 67 named with 2026-09-01 and 68 silent at both, shallow skip announced and 69 silent at both, deleting 66 silent at both
- **Evidence:** tools/memory-tree/gen_build_index.py@d165cb2e:11717
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-5
- **Made-by:** owner
- **Origin:** written
