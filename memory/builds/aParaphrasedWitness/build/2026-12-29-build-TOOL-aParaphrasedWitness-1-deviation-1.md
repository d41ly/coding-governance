# TOOL-aParaphrasedWitness-1 deviation 1 — the arm holds a sixth case, since the edited one cannot see the manifest condition removed

**Serves:** deviation TOOL-aParaphrasedWitness-1

- **Departs from:** `TOOL-aParaphrasedWitness-1@rev-1` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** sections 4 and 7 give the arm five cases and say it reds with the manifest condition of the take-over removed, and AC6 names `edited` as the case that sees it.
- **After:** the arm holds a sixth case, `added`: a finished up, no fact edited, and a bullet added to the section at a held tag. It is the case that reds under that break. The program is as the spec says.
- **Cause:** builder discovery
- **Reason:** `edited` also rewrites the overlay, which then holds neither its before bytes nor its after hash, so the third condition stops the take-over by itself and the case stays green with the second one gone.
- **Evidence:** `tools/govkit/selftest.py#check_kickoff_facts_moved`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aParaphrasedWitness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aParaphrasedWitness-1
- **Made-by:** lease-aParaphrasedWitness
- **Origin:** written
