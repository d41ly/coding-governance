# DEPL-dShippedRelease-64 deviation 1106 — one sentence of the upgrade page names what the check now fails

**Serves:** deviation DEPL-dShippedRelease-64

- **Departs from:** `DEPL-dShippedRelease-64@rev-4` [5 Production-readiness checklist]
- **Hand-off:** spec-to-code
- **Before:** User docs do not apply, because no surface a reader of the help pages meets changes, and the files list names no page.
- **After:** The sentence of help/upgrade-steps.md on check-receipt.py names a token and a user name beside the password, and says that an ssh address keeps its user.
- **Cause:** builder discovery
- **Reason:** That page already lists what the check fails, and an adopter whose bar turns red reads it there. No open unit holds the page.
- **Evidence:** `help/upgrade-steps.md`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-64
- **Made-by:** lease-dShippedRelease
- **Origin:** written
