# TOOL-aNamedLanding-1 deviation 8 — six more readers act on a declaration's refusal

**Serves:** deviation TOOL-aNamedLanding-1

- **Departs from:** `TOOL-aNamedLanding-1@rev-3` [§2 S4, §4 The readers]
- **Hand-off:** spec-to-code
- **Before:** four readers do not fall back after a declaration's refusal, and every caller of a ladder copy outside the table and S4 needs no edit of its own
- **After:** `derive_origin_sha`, `read_withdrawn_parents`, `check_parent_interfaces`, `read_decision_registers`, `read_binding` and the driver's `resolve_landed_tip` test the refusal's opening too. The first two raise with the reason, the third returns it with 2, the fourth says it on stderr and lists no register, the fifth carries it as `why` beside `not-local`, and the last leaves the tip and the branch empty, so its note prints the reason. Any other refusal keeps the local answer
- **Cause:** review finding
- **Reason:** finding M2 of the closing review's round 1 report: each dropped the reason and answered from this clone's own data. `read_decision_registers` does not raise because the merge it is read after already stands, and `read_binding` does not because `act_binding.py` calls it with no handler for one
- **Evidence:** the plant `refusals` of `tools/loop/claim.py`, the two ladder cases each of `tools/loop/loop_parents.py` and `tools/loop/loop_transition.py`, `tools/runtime/selftest.py#test_declaration_refused` and the landed-tip arm of `tools/unattended/unattended.test.sh`
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of TOOL-aNamedLanding-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-1
- **Made-by:** owner
- **Origin:** written
