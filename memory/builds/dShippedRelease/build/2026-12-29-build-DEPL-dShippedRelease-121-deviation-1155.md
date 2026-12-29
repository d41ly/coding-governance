# DEPL-dShippedRelease-121 deviation 1155 — the suite plants the failing cases of AC2, and AC1's was seen by a probe

**Serves:** deviation DEPL-dShippedRelease-121

- **Departs from:** `DEPL-dShippedRelease-121@rev-4` [7 New arm]
- **Hand-off:** spec-to-code
- **Before:** The suite's arm covers source-update, its failing case the check called above the source-mode branch of _cmd_update.
- **After:** The suite runs source-update with the variable assigned, as it runs every case. Its new arm, check_case_env, plants the failing cases of the guard. The check called above that branch was planted in a scratch clone, by hand.
- **Cause:** builder discovery
- **Reason:** That plant needs a whole scratch gov and a second run of the verb in every bar, to show red an assertion that landed with DEPL-dShippedRelease-101.
- **Evidence:** `tools/govkit/selftest.py#check_case_env`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-121
- **Made-by:** lease-dShippedRelease
- **Origin:** written
