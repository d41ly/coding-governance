# DEPL-dShippedRelease-86 deviation 985 — the stop stands in the walk, and derive_pick_stop is not minted

**Serves:** deviation DEPL-dShippedRelease-86

- **Departs from:** `DEPL-dShippedRelease-86@rev-5` [2 S1, S2 and 4, Inventory]
- **Hand-off:** spec-to-code
- **Before:** derive_pick_stop returns the newest SHA with any release record for E, and run_release_pick walks down to it, the change this unit makes to a walk that stops at the floor.
- **After:** Nothing of the stop was left to build. DEPL-dShippedRelease-15 ended the walk of read_pick_candidate, at 8eacc015fe, at the newest commit with a release record of any outcome, and that function answers the stop as its second value, the commit and its record's fields. No function named derive_pick_stop is minted. This unit adds the cases that read the rule.
- **Cause:** builder discovery
- **Reason:** A function of its own would read the remote and the line a second time for an answer the walk has already, and no reader asks for it. DEPL-dShippedRelease-91, -124 and -134 name derive_pick_stop, and find their stop in that second value.
- **Evidence:** `tools/integrations/release.py#read_pick_candidate`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-86
- **Made-by:** lease-dShippedRelease
- **Origin:** written
