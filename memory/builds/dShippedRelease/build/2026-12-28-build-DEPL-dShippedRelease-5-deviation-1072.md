# DEPL-dShippedRelease-5 deviation 1072 — the item is looked up before it is raised, and one end of a release asks once

**Serves:** deviation DEPL-dShippedRelease-5

- **Departs from:** `DEPL-dShippedRelease-5@rev-6` [2 S5, S6, S7, 7 New arm]
- **Hand-off:** spec-to-code
- **Before:** S6 rests on the mailbox's duplicate rule for the second raise, S5 raises on any end that is not verified, and S7 gives test_release_held the landed commit.
- **After:** The step reads the item by its key and raises only where there is none, so that rule answers two nodes that raise at once. An end that an answer was given over asks nobody again. test_release_held takes the root alone. The failing case of release-ceiling-twice is the turn taken out of the key and a time put in.
- **Cause:** builder discovery
- **Reason:** The step needs the item's answer, and has the item in hand by then. Without the second rule a keep-waiting over a release that ended held would be asked again at once.
- **Evidence:** `tools/loop/deploy_items.py#run_release_step`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-5
- **Made-by:** lease-dShippedRelease
- **Origin:** written
