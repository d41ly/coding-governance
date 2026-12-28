# DEPL-dShippedRelease-27 deviation 1031 — a landing the squash check could not read is refused under refuse

**Serves:** deviation DEPL-dShippedRelease-27

- **Departs from:** `DEPL-dShippedRelease-27@rev-7` [4]
- **Hand-off:** spec-to-code
- **Before:** S4 and the table of section 4 state what each value does with a squash, and not what the lander does where the check gives no answer.
- **After:** Under `refuse` a check that gives no answer refuses, exit 1 with nothing pushed. Under the other two values it prints one line and the landing goes on. The lander reads the key itself and hands the value to `check-squash`, so one landing reads it once.
- **Cause:** builder discovery
- **Reason:** The value says that a squash does not land, and an unread range is no evidence that there is none.
- **Evidence:** `tools/push-main.sh#check_squash_landing`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-27
- **Made-by:** lease-dShippedRelease
- **Origin:** written
