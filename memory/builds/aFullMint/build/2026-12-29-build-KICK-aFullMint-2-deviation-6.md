# KICK-aFullMint-2 deviation 6 — the fix pass writes two files the spec does not name

**Serves:** deviation KICK-aFullMint-2

- **Departs from:** `KICK-aFullMint-2@rev-2` [§4 Files touched (estimate)]
- **Hand-off:** spec-to-code
- **Before:** §3 rules out any edit of tools/govkit/, and the files list names neither tools/govkit/selftest.py nor tools/run-gates/selftest-budgets.txt.
- **After:** This pass edits check_mint_verb in the govkit suite and two budget rows. No line of the engine changes.
- **Cause:** builder discovery
- **Reason:** The closing review reads both units of the build, and its fix brief gives the findings on the other unit's suite and on the budget rows to this one pass.
- **Evidence:** `tools/govkit/selftest.py#check_mint_verb`; items 5 to 7 of the fix brief
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aFullMint under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** KICK-aFullMint-2
- **Made-by:** lease-aFullMint
- **Origin:** written
