# TOOL-aSelfIndexedClose-2 deviation 3 — both texts state one rule for a later render, with its value

**Serves:** deviation TOOL-aSelfIndexedClose-2

- **Departs from:** TOOL-aSelfIndexedClose-2@rev-1
- **Hand-off:** spec-to-code
- **Before:** §4 quotes a fold text that says nothing of later renders and a step 6 that passes a bare `--input prompt=` on them, and has the cut of the fold text close at `Render the spec writer`.
- **After:** both texts say that every later render of the build passes `--input prompt=<the build's own brief>`, never that record, and that only a later fold's or revision's own render passes the record it names. The cut of the fold text closes at `When it returns, the spec`, after that sentence, and the arm holds the rule in both cuts.
- **Cause:** review finding
- **Reason:** a fold record is a second brief record, so the next render with no option refuses, and a bare option lets a session pass the revision record on with nothing reported. Items M1 and M2 of round 1 of the closing review.
- **Evidence:** the arm `check_brief_texts_arm` in `tools/roles/render_agents.py`, red for each text with the option bare, the rule taken out and the value turned to the record, and green without them. (DERIVED from a direct call of the arm)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass, under the policy value `build.divergence: proceed-recorded`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSelfIndexedClose-2
- **Made-by:** lease-aSelfIndexedClose
- **Origin:** written
