# DEPL-dShippedRelease-90 deviation 984 — AC1 is walked over another landing of the build, and an earlier one is read

**Serves:** deviation DEPL-dShippedRelease-90

- **Departs from:** `DEPL-dShippedRelease-90@rev-4` [6 AC1]
- **Hand-off:** spec-to-code
- **Before:** The case review-forged-old-report closes on a real report of an earlier landing.
- **After:** review-forged-old-report is a name of core-routes, where the report and the field that dispose-landing wrote for one landing hold the close of the other. In engine-two-runs-queue the report of the spec run's landing is read by check_review_field for a later landing of the build, with no close of its own.
- **Cause:** builder discovery
- **Reason:** In core-routes the later landing is red, so its close is held by its core ahead of the review. Item 12 of the brief keeps a further walk out of the longest case. The head of the range decides both.
- **Evidence:** `tools/loop/deploy_fixture.py#check_review_report`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-90
- **Made-by:** lease-dShippedRelease
- **Origin:** written
