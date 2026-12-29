# DEPL-dShippedRelease-16 deviation 1144 — the grant is proved, and an offer already there is found, before the clone

**Serves:** deviation DEPL-dShippedRelease-16

- **Departs from:** `DEPL-dShippedRelease-16@rev-4` [4 Design The offer]
- **Hand-off:** spec-to-code
- **Before:** The clone and the update run first, and check_grant_scope is called just before the push.
- **After:** The secret is asked for, then the offer's branch is looked for on the remote, then the grant is proved, and only then is the branch cloned. A branch that holds an offer of the release reads already offered, one that gov did not make is undeliverable, and the push takes a lease that the branch is new.
- **Cause:** builder discovery
- **Reason:** A grant that is too wide or an offer that is there already costs no clone and no update, and no push can land over a commit of the adopter's.
- **Evidence:** `tools/govkit/offer.py#run_offer`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-16
- **Made-by:** lease-dShippedRelease
- **Origin:** written
