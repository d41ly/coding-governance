# DEPL-dShippedRelease-135 deviation 1056 — a row of the word sets holds the admitted words to the harness's script

**Serves:** deviation DEPL-dShippedRelease-135

- **Departs from:** `DEPL-dShippedRelease-135@rev-4` [7 New arm]
- **Hand-off:** spec-to-code
- **Before:** Section 7 declares one arm, a success-shaped return, and nothing compares the words S1 admits with the ones the harness writes.
- **After:** VERDICT_SETS gains the row clean-words-one-set, which the case engine-walk and the module's selftest ask. It reads the exit, the notes and the kind out of the harness's script, and a word respelled there is a miss.
- **Cause:** builder discovery
- **Reason:** The build brief asks for that comparison, as DEPL-dShippedRelease-84 compares its verdicts. Without it a respelled note shows only at the first real review.
- **Evidence:** `tools/loop/deploy_items.py#read_clean_words`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-135
- **Made-by:** lease-dShippedRelease
- **Origin:** written
