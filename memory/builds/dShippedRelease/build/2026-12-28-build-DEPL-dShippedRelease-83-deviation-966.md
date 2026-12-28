# DEPL-dShippedRelease-83 deviation 966 — the test for a verdict line stays, as the second term of the answer

**Serves:** deviation DEPL-dShippedRelease-83

- **Departs from:** `DEPL-dShippedRelease-83@rev-6` [4 Supersedes]
- **Hand-off:** spec-to-code
- **Before:** Unit 73 S2 is superseded whole, its test for a verdict line with it, and the verdict term comes with DEPL-dShippedRelease-84.
- **After:** The path is the first term. A report that states no verdict line still holds the close, by the same VERDICT_LINE test as before, and prints forged · verdict, the word DEPL-dShippedRelease-84 gives that term.
- **Cause:** builder discovery
- **Reason:** Without the test a report that states nothing would close a build from this commit until DEPL-dShippedRelease-84 lands, which the code before this unit refused.
- **Evidence:** `tools/loop/deploy_items.py#check_review_field`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-83
- **Made-by:** lease-dShippedRelease
- **Origin:** written
