# TOOL-dSteadyBar-8 deviation 14 — the marked function also resolves a bare token the fixture-population site left alone

**Serves:** deviation TOOL-dSteadyBar-8

- **Departs from:** `TOOL-dSteadyBar-8@rev-1` [4. Design, S7 and S8, the prefix token]
- **Hand-off:** spec-to-code
- **Before:** the marked function gives the same text as each site for a named tool root
- **After:** it does for every site but check_fixture_population, whose old form replaced the token only before a slash; a bare token in an argv now reads as the tool root there
- **Cause:** builder discovery
- **Reason:** the argv set is only compared with tracked fixture paths, which a bare tool root never equals, so no verdict moves
- **Evidence:** tools/run-gates/leg_factory.py#check_fixture_population
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-8
- **Made-by:** lease-dSteadyBar
- **Origin:** written
