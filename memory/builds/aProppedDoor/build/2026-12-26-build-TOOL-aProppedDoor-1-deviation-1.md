# TOOL-aProppedDoor-1 deviation 1 — the red case of AC1 is seen only when the README is asked alone

**Serves:** deviation TOOL-aProppedDoor-1

- **Departs from:** `TOOL-aProppedDoor-1@rev-1` [§6 AC1]
- **Hand-off:** spec-to-code
- **Before:** AC1 asks for five files and is red when the build READMEs select no item, so that the README of the parent build keeps the bytes of the base.
- **After:** arm 1t-m of the canary asks for its four files together and then for the README alone, and the second question is the one the staged break turns red.
- **Cause:** builder discovery
- **Reason:** the five files hold `memory/LIVE.md`, whose row selects the same write, so with the break staged the parent README is still rendered and all five still read expected.
- **Evidence:** `tools/run-gates/regen.py#run_expected`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-1
- **Made-by:** lease-aProppedDoor
- **Origin:** written
