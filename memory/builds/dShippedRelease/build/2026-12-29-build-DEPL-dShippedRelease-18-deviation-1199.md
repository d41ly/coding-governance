# DEPL-dShippedRelease-18 deviation 1199 — the arm is a case of the release fixture

**Serves:** deviation DEPL-dShippedRelease-18

- **Departs from:** `DEPL-dShippedRelease-18@rev-4` [7 Gates New arm]
- **Hand-off:** spec-to-code
- **Before:** The arm is in tools/govkit/selftest.py.
- **After:** It is the case gov-first of kit_release.py, which selftest.py runs with the other cases of that fixture, and every other case now cuts commits that hold a green record.
- **Cause:** builder discovery
- **Reason:** A scratch remote, a clone, landing records and the mailbox are what that fixture builds, and the suite already runs each of its cases.
- **Evidence:** `tools/govkit/kit_release.py#check_gov_first_case`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-18
- **Made-by:** lease-dShippedRelease
- **Origin:** written
