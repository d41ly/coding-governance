# DEPL-dShippedRelease-13 deviation 869 — the naming pin and the suite budget move with the two shell files

**Serves:** deviation DEPL-dShippedRelease-13

- **Departs from:** `DEPL-dShippedRelease-13@rev-7` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** The estimate names `tools/run-gates/post-merge.sh` and `tools/push-main.test.sh`, and neither the naming pin nor the suite budget that grade them.
- **After:** `.lexicon.conf` counts the two names of the inline wrong-shell block that the post-merge script now carries, and `tools/run-gates/selftest-budgets.txt` prices rows pm10 to pm12.
- **Cause:** builder discovery
- **Reason:** The block is a gated copy, so its names cannot change in one file, and the budget row stated no cost for the three new rows.
- **Evidence:** `tools/run-gates/post-merge.sh#refuse_wrong_shell`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-13
- **Made-by:** lease-dShippedRelease
- **Origin:** written
