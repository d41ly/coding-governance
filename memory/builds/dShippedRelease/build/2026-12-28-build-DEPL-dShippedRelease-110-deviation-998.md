# DEPL-dShippedRelease-110 deviation 998 — nothing filed is read off the clone's own request files, not a stub's log

**Serves:** deviation DEPL-dShippedRelease-110

- **Departs from:** `DEPL-dShippedRelease-110@rev-4` [6 AC2]
- **Hand-off:** spec-to-code
- **Before:** The intake stub's log is empty after a report stating none or ambiguous is refused.
- **After:** The case compares every patch request under the clone's own requests folder before and after each refusal, and they are the same.
- **Cause:** builder discovery
- **Reason:** The case runs the real intake and holds no stub of it. A stub's log would say nothing of what the shipped intake filed.
- **Evidence:** `tools/loop/deploy_fixture.py#check_review_disposed`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-110
- **Made-by:** lease-dShippedRelease
- **Origin:** written
