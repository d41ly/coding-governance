# DEPL-dShippedRelease-15 deviation 921 — the verify's owner item has a key of its own

**Serves:** deviation DEPL-dShippedRelease-15

- **Departs from:** `DEPL-dShippedRelease-15@rev-8` [2, S7 and S9]
- **Hand-off:** spec-to-code
- **Before:** Every owner item of this unit has the key of the commit's eight digits and the environment, and a verify that gave no answer raises one of the four kinds.
- **After:** The item release-retry of a verify ends its key with the word verify. The promotion's item keeps the key as written.
- **Cause:** builder discovery
- **Reason:** A promotion and a verify of one commit in one environment would share the kind and the key, so the mailbox would read the second as a duplicate and the pass would take the first one's answer for it.
- **Evidence:** `tools/integrations/release.py#read_retry_answer`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-15
- **Made-by:** lease-dShippedRelease
- **Origin:** written
