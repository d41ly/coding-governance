# DEPL-dShippedRelease-135 deviation 1054 — the record quotes the note as it stands, since only two notes are admitted

**Serves:** deviation DEPL-dShippedRelease-135

- **Departs from:** `DEPL-dShippedRelease-135@rev-4` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** Unit 113 S2 folds the note to one line, against a note that states a second verdict. This spec does not name that fold.
- **After:** The fold is gone from the clean record. A note with a second line is refused by the key note, exit 2, and the case that wrote one into a record now reads that refusal.
- **Cause:** builder discovery
- **Reason:** Behind an admission of two literals the fold can act on nothing, and a dead guard reads as cover.
- **Evidence:** `tools/loop/deploy_items.py#render_clean_record`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-135
- **Made-by:** lease-dShippedRelease
- **Origin:** written
